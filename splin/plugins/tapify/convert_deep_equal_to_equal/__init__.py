from splin.plugins.tapify._guards import is_primitive


def report():
    return 'Use t.equal when you compare with a primitive'


def replace():
    return {
        't.deep_equal(__a, __b)': 't.equal(__a, __b)',
        't.deep_equal(__a, __b, __c)': 't.equal(__a, __b, __c)',
    }


def match():
    return {
        't.deep_equal(__a, __b)': lambda variables, _: is_primitive(variables['__b']),
        't.deep_equal(__a, __b, __c)': lambda variables, _: is_primitive(variables['__b']),
    }
