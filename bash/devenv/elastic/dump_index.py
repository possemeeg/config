import argparse
import asyncio
import json

from es import ES

async def do_it(args):
    async with ES(args.environment) as es:
        str_json = json.dumps(await es.get_index_mapping(args.index), indent=2)
        print(str_json)

if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument('-e', '--environment', required=True)
    parser.add_argument('-i', '--index', required=True)

    asyncio.run(do_it(parser.parse_args()))

