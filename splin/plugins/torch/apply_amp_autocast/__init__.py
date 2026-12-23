from splin import template
from splin.plugins._library import call_mover

TABLE = {
    'torch.cuda.amp.autocast': 'torch.amp.autocast',
    'torch.cpu.amp.autocast': 'torch.amp.autocast',
}


def report():
    return "Use 'torch.amp.autocast()'"


def accept(args):
    return all(arg.keyword for arg in args)


def rewrite(path, old):
    device = template(f"f('{old.split('.')[1]}')").args[0]
    path.node.args = [device, *path.node.args]


include, filter, fix = call_mover(TABLE, accept=accept, rewrite=rewrite)
