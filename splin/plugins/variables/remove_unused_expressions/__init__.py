from splin.operator import remove
from splin.types import type_of

UNUSED = ('Comparison', 'Float', 'Integer', 'Name')
GUARDS = ('Try', 'TryStar', 'With')


def report():
    return 'Remove unused expression'


def include():
    return ['Expr']


def filter(path):
    if type_of(path.node.value) not in UNUSED or len(path.parent.node.body) != 1:
        return False
    return not path.find_parent(_is_guard)


def fix(path):
    remove(path.parent)


def _is_guard(path):
    return type_of(path.node) in GUARDS
