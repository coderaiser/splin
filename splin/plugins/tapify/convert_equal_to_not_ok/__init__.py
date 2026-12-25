from splin.plugins.tapify._guards import is_constant
from splin.types import isSimpleString

FALSY = ('None', 'False')


def report():
    return 'Use t.not_ok when you compare with None, False or an empty string'


def replace():
    return {
        't.equal(__a, __b)': 't.not_ok(__a)',
        't.equal(__a, __b, __c)': 't.not_ok(__a, __c)',
        't.deep_equal(__a, __b)': 't.not_ok(__a)',
        't.deep_equal(__a, __b, __c)': 't.not_ok(__a, __c)',
        't.equal(__a)': 't.not_ok(__a)',
        't.not_equal(__a)': 't.ok(__a)',
    }


def match():
    return {
        't.equal(__a, __b)': _is_falsy,
        't.equal(__a, __b, __c)': _is_falsy,
        't.deep_equal(__a, __b)': _is_none,
        't.deep_equal(__a, __b, __c)': _is_none,
    }


def _is_none(variables, path):
    return is_constant(path, variables['__b'], FALSY)


def _is_falsy(variables, path):
    value = variables['__b'].value
    is_empty = isSimpleString(value) and value.evaluated_value == ''
    return is_empty or _is_none(variables, path)
