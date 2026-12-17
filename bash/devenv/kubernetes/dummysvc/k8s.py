import subprocess

def capt_proc_err(proc):
    def wrapped_proc(*args, **kwargs):
        try:
            return proc(*args, **kwargs)
        except subprocess.CalledProcessError as e:
            print('Error', e)
    return wrapped_proc

@capt_proc_err
def get_svc(args):
    cmd = f'kubectl get svc -n {args.namespace}'
    return subprocess.check_output([
        'sudo', 'su', args.k8ssudo, '-c', cmd]
        ).decode()

@capt_proc_err
def create_dep(name, namespace, image):
    return subprocess.check_output([
        'kubectl', 'create', 'deployment',
        name, '-n', namespace, f'--image={image}']).decode()

@capt_proc_err
def expose_dep(name, namespace, type, ports, target_port):
    return subprocess.check_output([
        'kubectl', 'expose', 'deployment', name, '-n', namespace,
        f'--type={type}', f'--port={",".join(ports)}',
        f'--target-port={target_port}']
        ).decode()

def create_and_expose_dep(name, namespace, image, type, ports, target_port):
    delete_svc(name, namespace)
    delete_dep(name, namespace)
    create_dep(name, namespace, image)
    expose_dep(name, namespace, type, ports, target_port)

@capt_proc_err
def delete_svc(name, namespace):
    return subprocess.check_output([
        'kubectl', 'delete', 'service', name, '-n', namespace
        ])

@capt_proc_err
def delete_dep(name, namespace):
    return subprocess.check_output([
        'kubectl', 'delete', 'deployment', name, '-n', namespace
        ])

@capt_proc_err
def create_namespace(namespace):
    return subprocess.check_output(['kubectl', 'create', 'ns', namespace])

