import asyncio
from pprint import pprint as pp

from es import ES

async def main():
    async with ES('logging') as es_logging:
        await es_logging.delete_index(index='trial-store-test-shard-1-2021-09-20')
        await es_logging.delete_index(index='trial-store-test-shard-5-2021-09-20')
        indecies = await es_logging.get_indices()
        pp(indecies)

if __name__ == '__main__':
    asyncio.run(main())

