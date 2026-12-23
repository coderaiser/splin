from splin import template
from splin.operator import createTypeChecker


def report():
    return "Remove useless 'object' base class"


def include():
    return ['ClassDef']


def filter(path):
    """'object' before another base changes the order of methods, so only the last goes."""
    bases = path.node.bases
    return bool(bases) and _is_object(bases[-1])


def fix(path):
    node = path.node
    bases = list(node.bases)[:-1]
    if bases:
        bases[-1].comma = template('f(a)').args[0].comma
    else:
        node.lpar = template('class A:\n    pass', statement=True).lpar
        node.rpar = template('class A:\n    pass', statement=True).rpar
    node.bases = bases


_is_object = createTypeChecker(
    [
        ('-: value -> !Name',),
        ('+: value.value', '=', 'object'),
    ]
)
