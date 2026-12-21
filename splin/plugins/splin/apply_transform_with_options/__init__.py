from splin.types import is_dict, is_float, is_integer, is_simple_string


def report():
    return "Use 't.transform_with_options()' instead of 't.transform()'"


def _is_literal(node):
    return is_simple_string(node) or is_integer(node) or is_float(node)


def _has_literal_option(variables, _path):
    options = variables['__b'].value
    if not is_dict(options) or not options.elements:
        return False
    return _is_literal(getattr(options.elements[0], 'value', None))


def match():
    return {'t.transform(__a, __b)': _has_literal_option}


def replace():
    return {
        't.transform(__a, __b)': 't.transform_with_options(__a, __b)',
        't.transform_with_options(__a)': 't.transform(__a)',
    }
