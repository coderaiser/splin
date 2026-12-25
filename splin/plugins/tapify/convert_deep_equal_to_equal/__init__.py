from splin.plugins.tapify._guards import is_comparable

TEMPLATES = ('t.deep_equal(__a, __b)', 't.deep_equal(__a, __b, __c)')


def report():
    return 'Use t.equal when you compare with a primitive'


def replace():
    return {
        't.deep_equal(__a, __b)': 't.equal(__a, __b)',
        't.deep_equal(__a, __b, __c)': 't.equal(__a, __b, __c)',
    }


def match():
    return dict.fromkeys(TEMPLATES, _is_comparable)


def _is_comparable(variables, path):
    return is_comparable(path, variables['__b'])
