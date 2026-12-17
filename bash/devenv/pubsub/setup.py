import argparse
from google.cloud import pubsub_v1

from common import configure_env, get_config

def main(args):
    configure_env()
    config = get_config(args)

    for topic in config['topics']:
        create_topic(config['project_id'], topic['id'])
    for subscription in config['subscriptions']:
        create_subscription(config['project_id'], subscription['topic_id'], subscription['id'])


def create_topic(project_id: str, topic_id: str) -> None:
    """Create a new Pub/Sub topic."""
    print('create_topic', project_id, topic_id)

    publisher = pubsub_v1.PublisherClient()
    topic_path = publisher.topic_path(project_id, topic_id)

    topic = publisher.create_topic(request={"name": topic_path})

    print(f"Created topic: {topic.name}")

def create_subscription(project_id: str, topic_id: str, subscription_id: str) -> None:
    """Create a new pull subscription on the given topic."""
    print('create_subscription', project_id, topic_id, subscription_id)

    publisher = pubsub_v1.PublisherClient()
    subscriber = pubsub_v1.SubscriberClient()
    topic_path = publisher.topic_path(project_id, topic_id)
    subscription_path = subscriber.subscription_path(project_id, subscription_id)

    with subscriber:
        subscription = subscriber.create_subscription(
            request={"name": subscription_path, "topic": topic_path}
        )

    print(f"Subscription created: {subscription}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-c', '--config-file', required=True)

    main(parser.parse_args())
