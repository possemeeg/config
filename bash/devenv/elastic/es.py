from elasticsearch.helpers import async_scan, async_bulk
from elasticsearch import RequestError
try:
    from trial_store import Trial
except:
    pass
from pprint import pprint as pp
import json
from collections import namedtuple

from config import get_async_elastic_client

FoundDoc = namedtuple('FoundDoc', 'ind doc')

class ES:
    def __init__(self, environment, *, default_index=None):
        self.environment = environment
        self.default_index = default_index

    async def __aenter__(self):
        self.elastic_client = get_async_elastic_client(self.environment)
        self.indices_client = self.elastic_client.indices
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.elastic_client.close()

    async def get_indices(self):
        return await self.indices_client.get_alias('*')

    async def get_index_settings(self, index=None, *, clean=False):
        index = self._index_param(index)
        settings = await self.indices_client.get_settings(index=index)
        settings = list(settings.values())[0]
        if clean:
            del settings['settings']['index']['version']
            del settings['settings']['index']['creation_date']
            del settings['settings']['index']['uuid']
            del settings['settings']['index']['provided_name']
            #settings['settings']['index']['analysis']['analyzer']['default_analyzer']['filter'].remove('icu_folding')
        return settings

    async def get_index_mapping(self, index=None):
        index = self._index_param(index)
        mapping = await self.indices_client.get_mapping(index=index)
        return list(mapping.values())[0]

    async def create_index(self, *, body, index=None):
        index = self._index_param(index)
        if await self.indices_client.exists(index=index):
            print(f'Index {index} already exists!')
            return

        try:
            await self.indices_client.create(index, body=body, error_trace=True)
        except RequestError as e:
            error = e.info.get('error', {}).get('reason', '')
            print(f'Error creating index: {error}')
            return

        print(f'Created index {index}')

    async def delete_index(self, *, index):
        try:
            await self.indices_client.delete(index)
            print(f'Index {index} deleted')
        except:
            print(f'Index {index} was not deleted')

    async def create_trial_index(self, new_index, number_of_shards):
        body=Trial._index.to_dict()
        dump_json('trial_index_from_code.json', body)
        body['settings']['number_of_shards'] = str(number_of_shards)

        await self.create_index(new_index, body=Trial._index.to_dict())

    async def search(self, index, query_body):
        index = self._index_param(index)
        return await self.elastic_client.search(
                index=index,
                body=query_body,
                )

    async def all_data(self, index):
        doc_count = 0
        async for doc in async_scan(
            index=index,
            client=self.elastic_client,
            request_timeout=10000,
            query={'query': {'match_all': {}}, 'sort': '_id'}
        ):
            yield FoundDoc(doc_count, doc)
            doc_count += 1

    async def search_data(self, *, query_body, index=None):
        index = self._index_param(index)
        doc_count = 0
        new_data = await self.search(index, query_body)
        for doc in new_data['hits']['hits']:
            yield FoundDoc(doc_count, doc)
            doc_count += 1


    async def copy_all(self, *, source_data, to_indexs):
        if isinstance(to_indexs, str):
            to_indexs = [to_indexs]

        if isinstance(source_data, list):
            async def gendata():
                for found_doc in source_data:
                    for index in to_indexs:
                        found_doc.doc['_index'] = index
                        yield found_doc.doc
        else:
            async def gendata():
                async for found_doc in source_data:
                    for index in to_indexs:
                        found_doc.doc['_index'] = index
                        yield found_doc.doc
                    last_doc_id = found_doc.doc['_id']
                    if not (found_doc.ind % 1000):
                        print(f'{found_doc.ind} documents copied (up to {last_doc_id})')

        #async for doc in gendata():
        #    pp(doc)
        #    breakpoint()
        #    pass
        await async_bulk(self.elastic_client, gendata())

    async def delete_doc(self, *, id, index=None):
        index = self._index_param(index)
        return await self.elastic_client.delete(index, _id)

    def _index_param(self, index):
        return index if index else self.default_index


def dump_json(filename, json_dict):
    with open(filename, 'w') as file_handle:
        json.dump(json_dict, file_handle, sort_keys=True, indent=4)

