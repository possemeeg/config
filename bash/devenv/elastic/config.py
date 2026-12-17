from elasticsearch import Elasticsearch, AsyncElasticsearch

HOSTS = {
        'local': {
            'hosts': [{
                'host': 'localhost',
                'port': 9200,
                'use_ssl': False,
            }],
            'scheme': 'http',
            },
        'staging': {
            'hosts': [{
                'host': '9c477881fa9746a1b7727a7e6083990e.europe-west1.gcp.cloud.es.io',
                'port': 9243,
                'use_ssl': True,
            }],
            'scheme': 'https',
            'auth': ('elastic', '2SKIssjHmjkUgnVWC0fPsfi2'),
            },
        'logging': {
            'hosts': [{
                'host': 'f2f41308543e417cb78eac6617d675af.europe-west1.gcp.cloud.es.io',
                'port': 9243,
                'use_ssl': True,
            }],
            'scheme': 'https',
            'auth': ('elastic', 'vvzT0RIgHXPHspWuCYohyISl'),
            },
        'production': {
            'hosts': [{
                'host': '6ae3363af41743009e8eb27f23c61c96.europe-west1.gcp.cloud.es.io',
                'port': 9243,
                'use_ssl': True,
                }],
            'scheme': 'https',
            'auth': ('elastic', 'D7fBbd7zxkAURUMREovRe2Jq'),
            }
        }

cached_clients = {}

def get_elastic_client(env):
    client = cached_clients.get(env)
    if client is None:
        client = Elasticsearch(
            hosts=HOSTS[env]['hosts'],
            scheme=HOSTS[env]['scheme'],
            http_auth=HOSTS[env].get('auth'),
            )
        cached_clients[env] = client
    return client

cached_async_clients = {}

def get_async_elastic_client(env):
    client = cached_async_clients.get(env)
    if client is None:
        client = AsyncElasticsearch(
            hosts=HOSTS[env]['hosts'],
            scheme=HOSTS[env]['scheme'],
            http_auth=HOSTS[env].get('auth'),
            )
        cached_async_clients[env] = client
    return client




