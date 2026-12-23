from splin import template
from splin.plugins._library import call_mover

TABLE = {
    'torch.cuda.amp.GradScaler': 'torch.amp.GradScaler',
}


def report():
    return "Use 'torch.amp.GradScaler()'"


def accept(_args):
    return True


def rewrite(path, _old):
    path.node.args = [template("f('cuda')").args[0], *path.node.args]


include, filter, fix = call_mover(TABLE, accept=accept, rewrite=rewrite, keeps_values=True)
