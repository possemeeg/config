import json
from google.cloud import pubsub_v1
import argparse
import yaml

from common import configure_env, get_config

def main(args):
    configure_env()
    config = get_config(args)
    message = get_message(args)
    topic_name = message['topic_name']

    topic_id = next(topic['id']
            for topic in config['topics'] if topic['name'] == topic_name)

    payload = json.dumps(message['payload']).encode("utf-8")

    publisher = pubsub_v1.PublisherClient()
    topic_path = publisher.topic_path(config['project_id'], topic_id)

    future = publisher.publish(topic_path, payload)

    print(future.result())

def get_message(args):
    with open(args.message_file, 'r') as message_fh:
        return yaml.load(message_fh, yaml.CLoader)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-c', '--config-file', required=True)
    parser.add_argument('-m', '--message-file', required=True)

    main(parser.parse_args())

