from splin.operator import createTypeChecker
from splin.types import isBooleanOperation


def report():
    return 'Chain the comparisons'


LESS = ('<', '<=')
GREATER = ('>', '>=')
PAIRS = [(one, other) for signs in (LESS, GREATER) for one in signs for other in signs]


def match():
    return {_from(one, other): isMiddle for one, other in PAIRS}


def replace():
    return {_from(one, other): f'__a {one} __b {other} __c' for one, other in PAIRS}


def _from(one, other):
    return f'__a {one} __b and __b {other} __c'


isPlainValue = createTypeChecker(
    [
        '+: -> Name',
        '+: -> Integer',
        '+: -> Float',
    ]
)


def isAlone(_variables, path):
    return not isBooleanOperation(path.parent.node)


isMiddle = createTypeChecker(
    [
        ('-: __b -> !', isPlainValue),
        ('+', isAlone),
    ]
)
