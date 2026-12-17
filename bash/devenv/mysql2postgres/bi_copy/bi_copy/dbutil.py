from os import path

from .config import get_config

def get_query(name):
    scripts_dir = get_config('general', 'scripts_dir')
    with open(path.join(scripts_dir, f'{name}.sql'), 'r') as f:
        return f.read()
