from splin.plugins.tapify._guards import is_constant


def report():
    return 'Use t.ok when you compare with True'


def replace():
    return {
        't.equal(__a, __b)': 't.ok(__a)',
        't.equal(__a, __b, __c)': 't.ok(__a, __c)',
        't.deep_equal(__a, __b)': 't.ok(__a)',
        't.deep_equal(__a, __b, __c)': 't.ok(__a, __c)',
    }


def match():
    return dict.fromkeys(replace(), _is_true)


def _is_true(variables, path):
    return is_constant(path, variables['__b'], ('True',))
