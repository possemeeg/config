import argparse
import re
from collections import namedtuple

from k8s import get_svc, create_and_expose_dep, create_namespace

Svc = namedtuple('Svc', 'name type cluster_ip external_ip ports age')

def copy_svc(args, *, whitelist=None):
    output = get_svc(args)
    for row in output.split('\n')[1:]:
        parts = re.split(r'\s+', row)
        if len(parts) != 6:
            continue
        svc = Svc(*parts)
        ports = [extract_port(port) for port in svc.ports.split(',')]
        if whitelist and svc.name not in whitelist:
            continue
        print('Copying', svc.name, svc.type, svc.ports, ports)
        create_and_expose_dep(svc.name, args.namespace,
                'k8s.gcr.io/echoserver:1.4', svc.type, ports, 8080)

def extract_port(port_str):
    match = re.match(r'([0-9]+)(?:\:[0-9]+){0,1}/TCP', port_str)
    if match:
        return match.group(1)

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--namespace', required=True)
    parser.add_argument('--k8ssudo', required=True)
    parser.add_argument('--create-ns')
    parser.add_argument('--whitelist')
    return parser.parse_args()

if __name__ == '__main__':
    args = parse_args()

    if args.create_ns:
        for namespace in args.create_ns.split(','):
            print('Creating namespace', namespace)
            create_namespace(namespace)

    copy_svc(args,
            whitelist=args.whitelist.split(',') if args.whitelist else None) 
