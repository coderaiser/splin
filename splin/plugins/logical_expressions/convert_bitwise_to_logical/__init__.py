from splin.plugins._test_context import is_test

MESSAGE = 'Use a logical operator instead of a bitwise one'


def report():
    return MESSAGE


def match():
    return {
        '__a | (not __b)': _is_test,
        '__a & (not __b)': _is_test,
    }


def replace():
    return {
        '__a | (not __b)': '__a or not __b',
        '__a & (not __b)': '__a and not __b',
    }


def _is_test(_variables, path):
    return is_test(path)
