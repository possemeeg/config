import sys
from subprocess import Popen
import signal
import yaml

with open(sys.argv[1]) as finp:
    config = yaml.safe_load(finp)

procs = [Popen(
    ['kubectl', '-n', config['namespace'],
        'port-forward', f'svc/{port["svc"]}', port['port']]) 
    for port in config['ports']]

def sig(sig, frame):
    print('\nStopping port forwarding')
    for proc in procs:
        proc.kill()

signal.signal(signal.SIGINT, sig)
[proc.wait() for proc in procs]

