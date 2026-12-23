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


isGuard = createTypeChecker(
    [
        '+: node -> Try',
        '+: node -> TryStar',
        '+: node -> With',
    ]
)


def isUnused(value):
    return type_of(value) in UNUSED


def isUnguarded(path):
    return not path.find_parent(isGuard)


filter = createTypeChecker(
    [
        ('-: node.value -> !', isUnused),
        ('-: parent.node.body.length', '!=', 1),
        ('+', isUnguarded),
    ]
)
