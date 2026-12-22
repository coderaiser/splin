from splin.types import isFloat, isInteger, isName, isSimpleString

SIGNS = ('+', '-', '*')


def report():
    return 'Use an augmented assignment'


def match():
    return {f'__a = __a {sign} __b': _is_literal for sign in SIGNS}


def replace():
    return {f'__a = __a {sign} __b': f'__a {sign}= __b' for sign in SIGNS}


def _is_literal(variables, _path):
    """With a literal a list is not changed in place."""
    target, value = variables['__a'], variables['__b']
    return isName(target) and (isInteger(value) or isFloat(value) or isSimpleString(value))
