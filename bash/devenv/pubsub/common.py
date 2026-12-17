import subprocess
import re
from os import environ
import yaml
import requests

def get_config(args):
    with open(args.config_file, 'r') as config_fh:
        return yaml.load(config_fh, yaml.CLoader)

def configure_env():
    completed_process = subprocess.run(
            ['gcloud', 'beta', 'emulators', 'pubsub', 'env-init'],
            capture_output=True)

    # out looks like this export PUBSUB_EMULATOR_HOST=localhost:8085
    match = re.match(
            r'^export[\s]+PUBSUB_EMULATOR_HOST=(.*)$',
            completed_process.stdout.decode())
    if not match:
        raise RuntimeError('Is pubsub running? Can''t get host and port.')

    host = match.group(1)

    # test connection
    try:
        resp = requests.get(f'http://{host}')
    except requests.exceptions.ConnectionError:
        raise RuntimeError('Is pubsub running?')

    environ['PUBSUB_EMULATOR_HOST'] = host


