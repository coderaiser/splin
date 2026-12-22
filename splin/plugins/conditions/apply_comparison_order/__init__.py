from splin import template
from splin.operator import replace_with
from splin.types import is_float, is_integer, is_name, is_simple_string, type_of

MIRRORED = {
    'Equal': '==',
    'NotEqual': '!=',
    'LessThan': '>',
    'GreaterThan': '<',
    'LessThanEqual': '>=',
    'GreaterThanEqual': '<=',
}


def report():
    return 'Put the value on the right side of the comparison'


def include():
    return ['Comparison']


def _is_value(node):
    if is_name(node):
        return node.value in ('True', 'False', 'None')
    return is_integer(node) or is_float(node) or is_simple_string(node)


def filter(path):
    node = path.node
    if len(node.comparisons) != 1 or type_of(node.comparisons[0].operator) not in MIRRORED:
        return False
    return _is_value(node.left) and not _is_value(node.comparisons[0].comparator)


def fix(path):
    node = path.node
    target = node.comparisons[0]
    operator = MIRRORED[type_of(target.operator)]
    variables = {'__a': target.comparator, '__b': node.left}
    replace_with(path, template(f'__a {operator} __b', variables))
