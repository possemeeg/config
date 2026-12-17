import argparse
import json
from collections import namedtuple
from pathlib import Path
import csv
import sys
from itertools import groupby
from operator import attrgetter
from elasticsearch.exceptions import TransportError
from logging import getLogger

from config import get_elastic_client

logger = getLogger(__name__)

Index = namedtuple('Index', 'environment index_name short_name')
Query = namedtuple('Query', 'body query_name')
SearchTask = namedtuple('SearchTask', 'indices queries')

def get_queries(args):
    with open(args.query_file, 'r') as read_file:
        raw = json.load(read_file)
        envs = raw.get('environments')
        if not envs:
            environment = args.environment
            if not environment:
                environment = raw.get('environment')
            if not environment:
                print('Expect environment if not in query file')
                return
            index = raw.get('index')
            if index is not None:
                return yeild_query_bodies(Index(environment, index, f'{environment}-{index}'), raw)
            indexes = raw.get('indexes')
            if indexes is not None:
                return yeild_query_bodies(
                        [Index(environment, index, f'{environment}-{index}') for index in indexes],
                        raw)
            return
        
        return yeild_query_bodies(
                [Index(env['environment'], env['index'], env['name']) for env in envs],
                raw)

def yeild_query_bodies(inds, raw):
    if isinstance(inds, Index):
        inds = [inds]

    body = raw.get('body', {})
    if body:
        return SearchTask(inds, [Query(body, None)])
    body_file_wildcard = raw.get('body_file_wildcard', {})
    if body_file_wildcard:
        files = sorted(Path('.').glob(body_file_wildcard))
        queries = []
        for query_file in files:
            with open(query_file, 'r') as read_file:
                json_cont = json.load(read_file)
                queries.append(Query(json_cont, query_file))
        return SearchTask(inds, queries)

def query(args):
    if args.out_file:
        with open(args.out_file, 'w') as outfile:
            return query_to_out(args, outfile)
    else:
        return query_to_out(args, sys.stdout)

def query_to_out(args, outfile):
    try:
        search_task = get_queries(args)
        #queries = sorted(, key=attrgetter('query_name'))

        if args.stats:
            csv_out = csv.writer(outfile, delimiter=',')
            headers = ['query']
            for ind in search_task.indices:
                headers.extend([f'{ind.short_name} took', f'{ind.short_name} hits'])
            csv_out.writerow(headers)
            outfile.flush()

        #for q in get_queries(args):
        #    print(q.index.short_name)


        for query in search_task.queries:
            row = [query.query_name]
            for ind in search_task.indices:
                elastic_client = get_elastic_client(ind.environment)
                result = elastic_client.search(
                    index=ind.index_name,
                    body=query.body
                )
                if args.stats:
                    row.extend([result['took'], result['hits']['total']])
                else:
                    json.dump(result, outfile)

            if args.stats:
                csv_out.writerow(row)
                outfile.flush()
    except TransportError as error:
        logger.error('ES error: %s', error.error)
        logger.error('ES error info: %s', json.dumps(error.info, indent=2))
        

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-f', '--query-file', required=True)
    parser.add_argument('-e', '--environment', required=False)
    parser.add_argument('-s', '--stats', action='store_true', required=False)
    parser.add_argument('-o', '--out-file', required=False)
    query(parser.parse_args())

