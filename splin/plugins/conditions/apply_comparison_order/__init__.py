from splin.types import is_float, is_integer, is_name, is_simple_string


def report():
    return 'Put the value on the right side of the comparison'


MIRRORED = {'==': '==', '!=': '!=', '<': '>', '>': '<', '<=': '>=', '>=': '<='}


def _is_value(node):
    if is_name(node):
        return node.value in ('True', 'False', 'None')
    return is_integer(node) or is_float(node) or is_simple_string(node)


def _is_reversed(variables, _path):
    return _is_value(variables['__a']) and not _is_value(variables['__b'])


def match():
    return {f'__a {sign} __b': _is_reversed for sign in MIRRORED}


def replace():
    return {f'__a {sign} __b': f'__b {mirrored} __a' for sign, mirrored in MIRRORED.items()}
