from splin.operator import createTypeChecker


def report():
    return 'Put the value on the right side of the comparison'


MIRRORED = {'==': '==', '!=': '!=', '<': '>', '>': '<', '<=': '>=', '>=': '<='}


def match():
    return {f'__a {sign} __b': _is_reversed for sign in MIRRORED}


def replace():
    return {f'__a {sign} __b': f'__b {mirrored} __a' for sign, mirrored in MIRRORED.items()}


def _is_constant(name):
    return name in ('True', 'False', 'None')


_is_value = createTypeChecker(
    [
        ('+: -> Integer',),
        ('+: -> Float',),
        ('+: -> SimpleString',),
        ('-: -> !Name',),
        ('+: value ->', _is_constant),
    ]
)


def _is_reversed(variables, _path):
    return _is_value(variables['__a']) and not _is_value(variables['__b'])
