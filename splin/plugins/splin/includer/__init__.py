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
    return {ASSIGN: isArrayOrString, RETURNS: isString}


def replace():
    return {ASSIGN: _wrap, RETURNS: RETURNS_ARRAY}


def _wrap(variables, _path):
    code = RETURNS_LIST if isList(variables['__a']) else RETURNS_ARRAY
    return template(code, variables, statement=True)


def isNested(_variables, path):
    return not is_top_level(path)


isArrayOrString = createTypeChecker(
    [
        ('-', isNested),
        ('+: __a -> List',),
        ('+: __a -> SimpleString',),
    ]
)


isString = createTypeChecker(
    [
        ('-', isNested),
        ('+: __a -> SimpleString',),
    ]
)
