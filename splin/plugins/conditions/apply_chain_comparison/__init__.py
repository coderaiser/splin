from splin import template
from splin.operator import replace_with
from splin.types import is_float, is_integer, is_name, type_of

SIGNS = {'LessThan': '<', 'LessThanEqual': '<=', 'GreaterThan': '>', 'GreaterThanEqual': '>='}


def report():
    return 'Chain the comparisons'


def include():
    return ['BooleanOperation']


def _single(node):
    if type_of(node) != 'Comparison' or len(node.comparisons) != 1:
        return None
    return node.comparisons[0] if type_of(node.comparisons[0].operator) in SIGNS else None


def _middle(node):
    if is_name(node) or is_integer(node) or is_float(node):
        return node.value
    return None


def filter(path):
    node = path.node
    parent = path.parent.node
    if type_of(node.operator) != 'And' or type_of(parent) == 'BooleanOperation':
        return False
    one, other = _single(node.left), _single(node.right)
    if not one or not other:
        return False
    is_less = [type_of(target.operator).startswith('Less') for target in (one, other)]
    middle = _middle(one.comparator)
    return is_less[0] == is_less[1] and middle is not None and middle == _middle(node.right.left)


def fix(path):
    node = path.node
    one, other = node.left.comparisons[0], node.right.comparisons[0]
    signs = [SIGNS[type_of(target.operator)] for target in (one, other)]
    variables = {'__a': node.left.left, '__b': one.comparator, '__c': other.comparator}
    replace_with(path, template(f'__a {signs[0]} __b {signs[1]} __c', variables))
