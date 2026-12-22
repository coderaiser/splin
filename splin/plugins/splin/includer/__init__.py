from splin import template
from splin.plugins.splin._to_function import is_top_level
from splin.types import isList, isSimpleString

ASSIGN = 'include = __a'
RETURNS = 'def include():\n    return __a'
RETURNS_LIST = 'def include():\n    return __a'
RETURNS_ARRAY = 'def include():\n    return [__a]'


def report():
    return 'Includer functions should return array'


def _is_array_or_string(variables, path):
    value = variables['__a']
    return is_top_level(path) and (isList(value) or isSimpleString(value))


def _is_string(variables, path):
    return is_top_level(path) and isSimpleString(variables['__a'])


def _wrap(variables, _path):
    code = RETURNS_LIST if isList(variables['__a']) else RETURNS_ARRAY
    return template(code, variables, statement=True)


def match():
    return {ASSIGN: _is_array_or_string, RETURNS: _is_string}


def replace():
    return {ASSIGN: _wrap, RETURNS: RETURNS_ARRAY}
