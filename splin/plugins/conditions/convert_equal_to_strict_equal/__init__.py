from splin import template
from splin.operator import replace_with
from splin.types import is_name, type_of


def _is_test(path):
    """Is only the truthiness of the value used?"""
    parent = path.parent
    kind = type_of(parent.node)
    if kind in ('If', 'While'):
        return parent.node.test == path.node
    if kind == 'UnaryOperation':
        return type_of(parent.node.operator) == 'Not'
    return kind == 'BooleanOperation' and _is_test(parent)


OPERATORS = {'Equal': 'is', 'NotEqual': 'is not'}


def report():
    return "Use 'is' to compare with 'None'"


def include():
    return ['Comparison']


def filter(path):
    node = path.node
    if len(node.comparisons) != 1 or type_of(node.comparisons[0].operator) not in OPERATORS:
        return False
    value = node.comparisons[0].comparator
    return is_name(value) and value.value == 'None' and _is_test(path)


def fix(path):
    node = path.node
    operator = OPERATORS[type_of(node.comparisons[0].operator)]
    replace_with(path, template(f'__a {operator} None', {'__a': node.left}))
