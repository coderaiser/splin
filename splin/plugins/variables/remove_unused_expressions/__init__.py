from splin.operator import createTypeChecker, remove
from splin.types import type_of

UNUSED = ('Comparison', 'Float', 'Integer', 'Name')
GUARDS = ('Try', 'TryStar', 'With')


def report():
    return 'Remove unused expression'


def include():
    return ['Expr']


def fix(path):
    remove(path.parent)


_is_guard = createTypeChecker(
    [
        '+: node -> Try',
        '+: node -> TryStar',
        '+: node -> With',
    ]
)


def _is_unused(value):
    return type_of(value) in UNUSED


def _is_unguarded(path):
    return not path.find_parent(_is_guard)


filter = createTypeChecker(
    [
        ('-: node.value -> !', _is_unused),
        ('-: parent.node.body.length', '!=', 1),
        ('+', _is_unguarded),
    ]
)
