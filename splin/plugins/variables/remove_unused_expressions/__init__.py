from splin.operator import remove
from splin.types import type_of

UNUSED = ('Comparison', 'Float', 'Integer', 'Name')
GUARDS = ('Try', 'TryStar', 'With')


def report():
    return 'Remove unused expression'


def include():
    return ['Expr']


def _is_guarded(path):
    """An error of the expression can be what the code is after."""
    while path.parent:
        path = path.parent
        if type_of(path.node) in GUARDS:
            return True
    return False


def filter(path):
    if type_of(path.node.value) not in UNUSED or len(path.parent.node.body) != 1:
        return False
    return not _is_guarded(path)


def fix(path):
    remove(path.parent)
