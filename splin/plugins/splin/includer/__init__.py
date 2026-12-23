from splin import template
from splin.operator import createTypeChecker
from splin.plugins.splin._to_function import is_top_level
from splin.types import isList

ASSIGN = 'include = __a'
RETURNS = 'def include():\n    return __a'
RETURNS_LIST = 'def include():\n    return __a'
RETURNS_ARRAY = 'def include():\n    return [__a]'


def report():
    return 'Includer functions should return array'


def match():
    return {ASSIGN: _is_array_or_string, RETURNS: _is_string}


def replace():
    return {ASSIGN: _wrap, RETURNS: RETURNS_ARRAY}


def _wrap(variables, _path):
    code = RETURNS_LIST if isList(variables['__a']) else RETURNS_ARRAY
    return template(code, variables, statement=True)


def _is_nested(_variables, path):
    return not is_top_level(path)


_is_array_or_string = createTypeChecker(
    [
        ('-', _is_nested),
        ('+: __a -> List',),
        ('+: __a -> SimpleString',),
    ]
)


_is_string = createTypeChecker(
    [
        ('-', _is_nested),
        ('+: __a -> SimpleString',),
    ]
)
