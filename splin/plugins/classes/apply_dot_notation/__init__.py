import keyword

from splin import template
from splin.operator import createTypeChecker, get_binding


def report():
    return 'Use dot notation'


def match():
    return {'getattr(__a, __b)': isDot}


def replace():
    return {'getattr(__a, __b)': _dot}


def _dot(variables, _path):
    name = variables['__b'].value.evaluated_value
    return template(f'__a.{name}', {'__a': variables['__a'].value})


isTarget = createTypeChecker(
    [
        '+: -> Attribute',
        '+: -> Call',
        '+: -> Name',
    ]
)


def isPlainName(name):
    return name.isidentifier() and not keyword.iskeyword(name) and not name.startswith('__')


def isGetattrBuiltin(_variables, path):
    return not get_binding(path, 'getattr')


isDot = createTypeChecker(
    [
        ('-: __a.value -> !', isTarget),
        ('-: __b.value -> !SimpleString',),
        ('-: __b.value.evaluated_value -> !', isPlainName),
        ('+', isGetattrBuiltin),
    ]
)
