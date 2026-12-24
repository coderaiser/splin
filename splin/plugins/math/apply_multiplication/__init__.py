from splin.types import isName


def report():
    return "Use '**' instead of a multiplication of a name by itself"


def match():
    return {'__a * __a': lambda variables, _path: isName(variables['__a'])}


def replace():
    return {'__a * __a': '__a ** 2'}
