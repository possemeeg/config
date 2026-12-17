import argparse
import subprocess

from k8s import create_and_expose_dep

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--name', required=True)
    parser.add_argument('--namespace', required=True)
    parser.add_argument('--image', required=True)
    parser.add_argument('--type', required=True)
    parser.add_argument('--ports', required=True)
    parser.add_argument('--target-port', required=True)
    return parser.parse_args()

if __name__ == '__main__':
    args = parse_args()

    create_and_expose_dep(args.name,
            args.namespace,
            args.image,
            args.type,
            args.ports.split(','),
            args.target_port)

