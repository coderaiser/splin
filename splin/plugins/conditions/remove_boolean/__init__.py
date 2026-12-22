from splin import template
from splin.operator import replace_with
from splin.types import is_name, type_of

BOOLEANS = ('all', 'any', 'bool', 'callable', 'hasattr', 'isinstance', 'issubclass')
EQUAL = ('Equal', 'Is')
OPERATORS = (*EQUAL, 'NotEqual', 'IsNot')


def report():
    return 'Remove useless comparison with a boolean'


def include():
    return ['Comparison']


def _is_boolean(node):
    """Is the value always a 'bool'?"""
    kind = type_of(node)
    if kind == 'Comparison':
        return True
    if kind == 'UnaryOperation':
        return type_of(node.operator) == 'Not'
    return kind == 'Call' and is_name(node.func) and node.func.value in BOOLEANS


def filter(path):
    node = path.node
    if len(node.comparisons) != 1 or type_of(node.comparisons[0].operator) not in OPERATORS:
        return False
    value = node.comparisons[0].comparator
    return is_name(value) and value.value in ('True', 'False') and _is_boolean(node.left)


def fix(path):
    node = path.node
    target = node.comparisons[0]
    is_equal = type_of(target.operator) in EQUAL
    if is_equal == (target.comparator.value == 'True'):
        replace_with(path, node.left)
        return
    is_wrapped = type_of(node.left) == 'Comparison' and not node.left.lpar
    text = 'not (__a)' if is_wrapped else 'not __a'
    if type_of(node.left) == 'Comparison' and node.left.lpar:
        text = 'not __a'
    replace_with(path, template(text, {'__a': node.left}))
