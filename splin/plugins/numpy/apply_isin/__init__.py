from splin import template
from splin.operator import extract
from splin.plugins._library import call_mover

TABLE = {
    'numpy.in1d': 'numpy.isin',
}


def report():
    return "Use 'np.isin().ravel()' instead of 'np.in1d()'"


def accept(args):
    return not any(arg.star for arg in args)


def rewrite(path, _old):
    isin = template(f'{extract(path.node.func)}()')
    isin.args = path.node.args
    path.node.func = template('__a.ravel', {'__a': isin})
    path.node.args = []


include, filter, fix = call_mover(TABLE, accept=accept, rewrite=rewrite)
