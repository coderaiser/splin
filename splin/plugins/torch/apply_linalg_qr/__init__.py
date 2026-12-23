from splin import template
from splin.operator import createTypeChecker
from splin.plugins._library import call_mover

TABLE = {
    'torch.qr': 'torch.linalg.qr',
}


def report():
    return "Use 'torch.linalg.qr()' instead of 'torch.qr()'"


isTensor = createTypeChecker(
    [
        '-: keyword -> +',
        '+: star -> -',
    ]
)


def isBoolean(arg):
    return getattr(arg.value, 'value', None) in ('False', 'True')


isSome = createTypeChecker(
    [
        ('-: keyword.value', '!=', 'some'),
        ('+', isBoolean),
    ]
)


def accept(args):
    tensor, *rest = args or [None]
    return isTensor(tensor) and len(rest) <= 1 and all(isSome(arg) for arg in rest)


def rewrite(path, _old):
    tensor, *rest = path.node.args
    mode = [template("f(mode='complete')").args[0] for arg in rest if arg.value.value == 'False']
    path.node.args = [tensor.with_changes(comma=template('f(a)').args[0].comma), *mode]


include, filter, fix = call_mover(TABLE, accept=accept, rewrite=rewrite)
