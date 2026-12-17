import json
from google.cloud import pubsub_v1

PROJECT_ID = 'antidote-infrastructure'
TOPIC_ID = 'dev-patient-events'
DATA = {
        'data': {
            'object_type': 'premium_profile',
            'action': 'updated',
            'object_id': '5aba3187-a665-57de-af67-88eb8d7fce50',
            }
        }


def pub_it():
    data = json.dumps(DATA).encode("utf-8")

    publisher = pubsub_v1.PublisherClient()
    topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

    future = publisher.publish(topic_path, data)

    print(future.result())


if __name__ == '__main__':
    pub_it()

