from splin import template
from splin.plugins._library import call_mover

TABLE = {
    'torch.chain_matmul': 'torch.linalg.multi_dot',
}


def report():
    return "Use 'torch.linalg.multi_dot()' instead of 'torch.chain_matmul()'"


def accept(args):
    return len(args) > 1 and not any(arg.star or arg.keyword for arg in args)


def rewrite(path, _old):
    path.node.args = template('f([__args])', {'__args': path.node.args}).args


include, filter, fix = call_mover(TABLE, accept=accept, rewrite=rewrite)
