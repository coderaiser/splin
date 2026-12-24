from splin.types import isName


def report():
    return 'Simplify the logical expression'


def match():
    return {
        '__a or __a': _is_name,
        '__a and __a': _is_name,
        '__a and __b or __a and __c': _is_name,
    }


def replace():
    return {
        '__a or __a': '__a',
        '__a and __a': '__a',
        '__a and __b or __a and __c': '__a and (__b or __c)',
    }


def _is_name(variables, _path):
    return isName(variables['__a'])
