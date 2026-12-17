import asyncio
import json
from contextlib import AsyncExitStack
from es import ES
import time
import csv
from collections import namedtuple
import sys

Destination = namedtuple('Destination', 'name es')

WorkingConfig = namedtuple('WorkingConfig',
        'es_source destinations')

QUERY_FILE = 'prod-query-01.json'
NUM_QUERY_REPS = 100

def get_prod_query():
    with open(QUERY_FILE, 'r') as fhandle:
        return json.load(fhandle)

async def recreate_test_indexes():
    async with AsyncExitStack() as exit_stack:
        source = await exit_stack.enter_async_context(ES('staging',
            default_index='trial-store'))
        test_1 = await exit_stack.enter_async_context(ES('logging',
            default_index='trial-store-test-shard-1-2021-09-20'))
        test_5 = await exit_stack.enter_async_context(ES('logging',
            default_index='trial-store-test-shard-5-2021-09-20'))

        from_index_settings = await source.get_index_settings(clean=True);
        from_index_settings.update(await source.get_index_mapping())

        from_index_settings['settings']['number_of_shards'] = '1'
        await test_1.delete_index(index=test_1.default_index)
        await test_1.create_index(body=from_index_settings)

        from_index_settings['settings']['number_of_shards'] = '5'
        await test_5.delete_index(index=test_5.default_index)
        await test_5.create_index(body=from_index_settings)

async def main():
    #await recreate_test_indexes()

    async with AsyncExitStack() as exit_stack:
        destinations = [
                Destination('staging existing',
                    await exit_stack.enter_async_context(ES('staging',
                        default_index='trial-store'))),
                Destination('logging 1 shard',
                    await exit_stack.enter_async_context(ES('logging',
                        default_index='trial-store-test-shard-1-2021-09-20'))),
                Destination('logging 5 shard',
                    await exit_stack.enter_async_context(ES('logging',
                        default_index='trial-store-test-shard-5-2021-09-20'))),

                ]
        config = WorkingConfig(
            await exit_stack.enter_async_context(ES('production',
                default_index='trial-store')),
            destinations)

        #print(json.dumps(await es_production.search(prod_index, get_prod_query()['body'])))

        await index_trials(config)

async def index_trials(config):
    prod_query = get_prod_query()['body']
    hits_per_call = prod_query['size']

    csv_out = csv.writer(sys.stdout)

    csv_out.writerow(['no of trials'] +
            [dest.name for dest in config.destinations])
    
    for ind in range(NUM_QUERY_REPS):
        prod_query['from'] = ind * hits_per_call
        data = [doc async for doc in
                config.es_source.search_data(query_body=prod_query)]
        row = ([len(data)] +
                [await timed_copy(dest.es, data) for dest in config.destinations])
        csv_out.writerow(row)
        sys.stdout.flush()

async def timed_copy(es, data):
    start = time.time()
    await es.copy_all(
            source_data=data,
            to_indexs=[es.default_index])
    return time.time() - start

if __name__ == '__main__':
    asyncio.run(main())
