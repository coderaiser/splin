from splin import template
from splin.operator import createTypeChecker
from splin.types import isComparison


def report():
    return 'Remove useless comparison with a boolean'


BOOLEANS = ('all', 'any', 'bool', 'callable', 'hasattr', 'isinstance', 'issubclass')
SIGNS = ('==', 'is', '!=', 'is not')
EQUAL = ('==', 'is')


def match():
    return {f'__a {sign} {value}': _is_boolean for sign in SIGNS for value in ('True', 'False')}


def replace():
    return {
        f'__a {sign} {value}': '__a' if (sign in EQUAL) == (value == 'True') else _negate
        for sign in SIGNS
        for value in ('True', 'False')
    }


def _negate(variables, _path):
    node = variables['__a']
    compared = isComparison(node)
    if not compared:
        return 'not __a'
    return template('not __a' if node.lpar else 'not (__a)', variables)


_is_boolean = createTypeChecker(
    [
        ('+: __a -> Comparison',),
        ('+: __a.operator -> Not',),
        ('-: __a -> !Call',),
        ('-: __a.func -> !Name',),
        ('+: __a.func.value ->', BOOLEANS.__contains__),
    ]
)
