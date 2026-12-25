from splin.types import type_of

LITERALS = ('Dict', 'Float', 'Integer', 'SimpleString')


def report():
    return "Use a list as args to 'called_with()'"


def match():
    return {
        't.called_with(__a, __b)': _is_literal,
        't.called_with(__a, __b, __c)': _is_literal,
    }


def replace():
    return {
        't.called_with(__a, __b)': 't.called_with(__a, [__b])',
        't.called_with(__a, __b, __c)': 't.called_with(__a, [__b], __c)',
    }


def _is_literal(variables, _path):
    return type_of(variables['__b'].value) in LITERALS
