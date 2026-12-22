from splin.types import isFloat, isInteger, isName, isSimpleString


def report():
    return 'Put the value on the right side of the comparison'


MIRRORED = {'==': '==', '!=': '!=', '<': '>', '>': '<', '<=': '>=', '>=': '<='}


def _is_value(node):
    if isName(node):
        return node.value in ('True', 'False', 'None')
    return isInteger(node) or isFloat(node) or isSimpleString(node)


def _is_reversed(variables, _path):
    return _is_value(variables['__a']) and not _is_value(variables['__b'])


def match():
    return {f'__a {sign} __b': _is_reversed for sign in MIRRORED}


def replace():
    return {f'__a {sign} __b': f'__b {mirrored} __a' for sign, mirrored in MIRRORED.items()}
