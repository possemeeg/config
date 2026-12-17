import argparse
import asyncio
import json

from es import ES

async def do_it(args):
    async with ES(args.environment) as es:
        print(await es.delete_doc(args.index, args.doc_id))

if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument('-e', '--environment', required=True)
    parser.add_argument('-i', '--index', required=True)
    parser.add_argument('-d', '--doc-id', required=True)

    args = parser.parse_args()

    assert args.environment == 'local' # remove at own risk

    asyncio.run(do_it(args))

