import argparse
import asyncio
from contextlib import AsyncExitStack
from pprint import pprint as pp


from es import ES

async def do_it(args):
    #existing_index = 'trial-store'
    #new_index_1 = 'trial-store-test-shard-1-2021-09-15'
    #new_index_5 = 'trial-store-test-shard-5-2021-09-15'

    async with AsyncExitStack() as exit_stack:
        assert args.destination_environment in {'local'}

        es_source = await exit_stack.enter_async_context(ES(args.source_environment))
        es_destingation = await exit_stack.enter_async_context(ES(args.destination_environment))

        #pp(await es_staging.get_indices())
        #pp(await es_logging.get_indices())

        #await es_logging.delete_index(index=new_index_1)
        #await es_staging.delete_index(index=new_index_1)

        from_index_settings = await es_source.get_index_settings(args.index, clean=True);
        from_index_settings.update(await es_source.get_index_mapping(args.index))
        from_index_settings['settings']['number_of_shards'] = '1'

        #await es_logging.create_trial_index(new_index_1, 1)
        await es_destingation.create_index(index = args.destination_index, body = from_index_settings)
        #await es_staging.create_index(new_index_1, body=from_index_settings)
        #await es_staging.create_trial_index(new_index_1, 1)

        #logging_indices = await es_logging.get_indices()
        #print('Logging: ', logging_indices.get('trial-store-test-shard-1-2021-09-15'))
        #staging_indices = await es_staging.get_indices()
        #print('Staging: ', staging_indices.get('trial-store-test-shard-1-2021-09-15'))

        #pp(await es_logging.get_index_settings(new_index_1))
        #pp(await es_staging.get_index_settings(new_index_5))

        await es_destingation.copy_all(
                source_data=es_source.all_data(args.index),
                to_indexs=[args.destination_index])


#{'_shards': {'failed': 0, 'skipped': 0, 'successful': 5, 'total': 5},
# 'hits': {'hits': [], 'max_score': 0.0, 'total': 389881},
# 'timed_out': False,
# 'took': 3}

# 'hits': {'hits': [{'_id': 'e54670ed-1104-515c-823c-0ccfec046a9a',

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-environment', required=True)
    parser.add_argument('--destination-environment', required=True)
    parser.add_argument('--index', required=True)
    parser.add_argument('--destination-index', required=True)
    asyncio.run(do_it(parser.parse_args()))

