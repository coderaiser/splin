from splin.operator import createTypeChecker


def report():
    return 'Put the value on the right side of the comparison'


MIRRORED = {'==': '==', '!=': '!=', '<': '>', '>': '<', '<=': '>=', '>=': '<='}


def match():
    return {f'__a {sign} __b': _is_reversed for sign in MIRRORED}


def replace():
    return {f'__a {sign} __b': f'__b {mirrored} __a' for sign, mirrored in MIRRORED.items()}


def isConstant(name):
    return name in ('True', 'False', 'None')


isValue = createTypeChecker(
    [
        ('+: -> Integer',),
        ('+: -> Float',),
        ('+: -> SimpleString',),
        ('-: -> !Name',),
        ('+: value ->', isConstant),
    ]
)


def _is_reversed(variables, _path):
    return isValue(variables['__a']) and not isValue(variables['__b'])
