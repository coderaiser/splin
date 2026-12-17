import re

from splin.types import is_simple_string

SIMPLE = re.compile(r'[\w\s-]+')


def report():
    return 't.match should be used with string pattern'


def _is_simple(variables, _path):
    pattern = variables['__b'].value
    return is_simple_string(pattern) and SIMPLE.fullmatch(pattern.evaluated_value) is not None


def match():
    return dict.fromkeys(
        (
            't.match(__a, re.compile(__b))',
            't.match(__a, re.compile(__b), __c)',
            't.not_match(__a, re.compile(__b))',
            't.not_match(__a, re.compile(__b), __c)',
        ),
        _is_simple,
    )


def replace():
    return {
        't.match(__a, re.compile(__b))': 't.match(__a, __b)',
        't.match(__a, re.compile(__b), __c)': 't.match(__a, __b, __c)',
        't.not_match(__a, re.compile(__b))': 't.not_match(__a, __b)',
        't.not_match(__a, re.compile(__b), __c)': 't.not_match(__a, __b, __c)',
    }
