from contextlib import ExitStack
import re
import uuid

ANT_REC_RE = re.compile(r'^#{0,1}(([0-9]+\.){3}[0-9]+\s([a-z\.]*(antidote|antdt)\.(me|dev))\n)$')
HOSTS_FILE = '/etc/hosts'

def main():
    '''
    Edit hosts
    '''
    switch_dest()
    switch_dest(True)

def switch_dest(local=False):
    sub = r'\1' if local else r'#\1'
    temp_file = get_temp_hosts_file_name()

    with ExitStack() as exit_stack:
        hosts = exit_stack.enter_context(open(HOSTS_FILE, 'r'))
        new_hosts = exit_stack.enter_context(open(temp_file, 'w'))
        for line in hosts:
            line = ANT_REC_RE.sub(sub, line)
            new_hosts.write(line)

def get_temp_hosts_file_name():
    return f'etc_hosts.{uuid.uuid4()}'



       

