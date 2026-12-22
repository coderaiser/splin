from splin.types import is_boolean_operation, is_float, is_integer, is_name


def report():
    return 'Chain the comparisons'


LESS = ('<', '<=')
GREATER = ('>', '>=')
PAIRS = [(one, other) for signs in (LESS, GREATER) for one in signs for other in signs]


def _is_middle(variables, path):
    middle = variables['__b']
    is_plain = is_name(middle) or is_integer(middle) or is_float(middle)
    return is_plain and not is_boolean_operation(path.parent.node)


def _from(one, other):
    return f'__a {one} __b and __b {other} __c'


def match():
    return {_from(one, other): _is_middle for one, other in PAIRS}


def replace():
    return {_from(one, other): f'__a {one} __b {other} __c' for one, other in PAIRS}
