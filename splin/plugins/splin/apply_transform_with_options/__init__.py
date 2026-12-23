from splin.operator import createTypeChecker
from splin.types import isDict


def report():
    return "Use 't.transform_with_options()' instead of 't.transform()'"


def match():
    return {'t.transform(__a, __b)': _has_literal_option}


def replace():
    return {
        't.transform(__a, __b)': 't.transform_with_options(__a, __b)',
        't.transform_with_options(__a)': 't.transform(__a)',
    }


_is_literal = createTypeChecker(
    [
        '+: -> Integer',
        '+: -> Float',
        '+: -> SimpleString',
    ]
)


def _has_literal_option(variables, _path):
    options = variables['__b'].value
    if not isDict(options) or not options.elements:
        return False
    return _is_literal(getattr(options.elements[0], 'value', None))
