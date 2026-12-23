from splin.operator import createTypeChecker
from splin.types import isBooleanOperation


def report():
    return 'Chain the comparisons'


LESS = ('<', '<=')
GREATER = ('>', '>=')
PAIRS = [(one, other) for signs in (LESS, GREATER) for one in signs for other in signs]


def match():
    return {_from(one, other): _is_middle for one, other in PAIRS}


def replace():
    return {_from(one, other): f'__a {one} __b {other} __c' for one, other in PAIRS}


def _from(one, other):
    return f'__a {one} __b and __b {other} __c'


_is_plain_value = createTypeChecker(
    [
        '+: -> Name',
        '+: -> Integer',
        '+: -> Float',
    ]
)


def _is_alone(_variables, path):
    return not isBooleanOperation(path.parent.node)


_is_middle = createTypeChecker(
    [
        ('-: __b -> !', _is_plain_value),
        ('+', _is_alone),
    ]
)
