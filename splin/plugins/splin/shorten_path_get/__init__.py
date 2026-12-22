from splin import template
from splin.types import isSimpleString

CHAIN = 'path.get(__a).get(__b)'


def report():
    return "Shorten 'path.get()'"


def match():
    return {CHAIN: _is_keys}


def replace():
    return {CHAIN: _shorten}


def _is_keys(variables, _path):
    return isSimpleString(variables['__a'].value) and isSimpleString(variables['__b'].value)


def _shorten(variables, _path):
    first, second = variables['__a'].value, variables['__b'].value
    key = f'{first.evaluated_value}.{second.evaluated_value}'
    return template('path.get(__a)', {'__a': template(repr(key))})
