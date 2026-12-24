from splin.types import isName

TYPES = ('bool', 'bytes', 'dict', 'float', 'frozenset', 'int', 'list', 'set', 'str', 'tuple')


def report():
    return "Use 'isinstance()' instead of 'type()'"


def match():
    return {
        'type(__a) == __b': _is_builtin,
        'type(__a) is __b': _is_builtin,
        'type(__a) != __b': _is_builtin,
        'type(__a) is not __b': _is_builtin,
    }


def replace():
    return {
        'type(__a) == __b': 'isinstance(__a, __b)',
        'type(__a) is __b': 'isinstance(__a, __b)',
        'type(__a) != __b': 'not isinstance(__a, __b)',
        'type(__a) is not __b': 'not isinstance(__a, __b)',
    }


def _is_builtin(variables, _path):
    kind = variables['__b']
    return isName(kind) and kind.value in TYPES
