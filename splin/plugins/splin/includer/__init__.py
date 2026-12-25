from functools import partial

from splin import template
from splin.operator import createTypeChecker
from splin.plugins.splin._to_function import is_top_level
from splin.types import isList

NAMES = ('include', 'exclude')


def report():
    return 'Includer functions should return array'


def match():
    return {
        **{f'{name} = __a': isArrayOrString for name in NAMES},
        **{f'def {name}():\n    return __a': isString for name in NAMES},
    }


def replace():
    return {
        **{f'{name} = __a': partial(_wrap, name) for name in NAMES},
        **{f'def {name}():\n    return __a': f'def {name}():\n    return [__a]' for name in NAMES},
    }


def _wrap(name, variables, _path):
    value = '__a' if isList(variables['__a']) else '[__a]'
    return template(f'def {name}():\n    return {value}', variables, statement=True)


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
