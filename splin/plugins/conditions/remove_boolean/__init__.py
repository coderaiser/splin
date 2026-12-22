from splin import template
from splin.types import is_name, type_of


def report():
    return 'Remove useless comparison with a boolean'


BOOLEANS = ('all', 'any', 'bool', 'callable', 'hasattr', 'isinstance', 'issubclass')
SIGNS = ('==', 'is', '!=', 'is not')
EQUAL = ('==', 'is')


def _is_boolean(variables, _path):
    """Is the value always a 'bool'?"""
    node = variables['__a']
    kind = type_of(node)
    if kind == 'Comparison':
        return True
    if kind == 'UnaryOperation':
        return type_of(node.operator) == 'Not'
    return kind == 'Call' and is_name(node.func) and node.func.value in BOOLEANS


def _negate(variables, _path):
    node = variables['__a']
    is_comparison = type_of(node) == 'Comparison'
    if not is_comparison:
        return 'not __a'
    return template('not __a' if node.lpar else 'not (__a)', variables)


def match():
    return {f'__a {sign} {value}': _is_boolean for sign in SIGNS for value in ('True', 'False')}


def replace():
    return {
        f'__a {sign} {value}': '__a' if (sign in EQUAL) == (value == 'True') else _negate
        for sign in SIGNS
        for value in ('True', 'False')
    }
