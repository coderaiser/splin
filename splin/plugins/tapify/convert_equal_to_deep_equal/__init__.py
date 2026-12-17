from splin.plugins.tapify._guards import is_collection


def report():
    return "Use 't.deep_equal()' when comparing Objects an Arrays"


def replace():
    return {
        't.equal(__a, __b)': 't.deep_equal(__a, __b)',
        't.equal(__a, __b, __c)': 't.deep_equal(__a, __b, __c)',
    }


def match():
    return {
        't.equal(__a, __b)': lambda variables, _: (
            is_collection(variables['__a']) or is_collection(variables['__b'])
        ),
        't.equal(__a, __b, __c)': lambda variables, _: (
            is_collection(variables['__a']) or is_collection(variables['__b'])
        ),
    }
