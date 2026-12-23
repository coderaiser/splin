from splin.operator import createTypeChecker, get_binding, is_simple
from splin.types import type_of


def report():
    return 'Simplify the ternary'


PLAIN = ('Attribute', 'Call', 'Dict', 'Float', 'Integer', 'List', 'Name', 'SimpleString', 'Tuple')


def match():
    return {
        'True if __a else False': lambda _variables, path: not get_binding(path, 'bool'),
        'False if __a else True': lambda variables, _path: type_of(variables['__a']) in PLAIN,
        '__a if __a else __b': lambda variables, _path: (
            _is_named(variables['__a']) and type_of(variables['__b']) in PLAIN
        ),
    }


def replace():
    return {
        'True if __a else False': 'bool(__a)',
        'False if __a else True': 'not __a',
        '__a if __a else __b': '__a or __b',
    }


_is_named = createTypeChecker(
    [
        ('+: -> Name',),
        ('-: -> !Attribute',),
        ('+', is_simple),
    ]
)
