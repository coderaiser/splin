from splin import template
from splin.operator import get_property
from splin.plugins._library import call_mover

TABLE = {
    'pandas.read_table': 'pandas.read_csv',
}


def report():
    return "Use 'read_csv()' instead of 'read_table()'"


def accept(args):
    return not any(arg.star for arg in args)


def rewrite(path, _old):
    args = path.node.args
    if not get_property(args, 'sep') and not get_property(args, 'delimiter'):
        path.node.args = [*args, template(r"f(sep='\t')").args[0]]


include, filter, fix = call_mover(TABLE, accept=accept, rewrite=rewrite)
