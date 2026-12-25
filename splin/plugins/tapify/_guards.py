from splin.operator import compare, createTypeChecker, get_binding
from splin.types import isAssign, isFloat, isInteger, isName, isSimpleString, type_of

CONSTANTS = ('None', 'True', 'False')


def is_primitive(argument):
    value = argument.value
    return (
        isSimpleString(value)
        or isInteger(value)
        or isFloat(value)
        or (isName(value) and value.value in CONSTANTS)
    )


is_collection = createTypeChecker(
    [
        '+: value -> List',
        '+: value -> Dict',
        '+: value -> Tuple',
    ]
)


def is_not_ok_sentinel(argument):
    value = argument.value
    if isName(value) and value.value in ('None', 'False'):
        return True
    return isSimpleString(value) and value.evaluated_value == ''


def bound_value(path, node):
    """The value of a name that is assigned one time."""
    if not isName(node):
        return None
    binding = get_binding(path, node.value)
    if not binding or not binding.constant or not isAssign(binding.path.node):
        return None
    return binding.path.node.value


def is_comparable(path, argument):
    """A value that 't.equal()' compares as 't.deep_equal()' does."""
    if is_primitive(argument) or type_of(argument.value) == 'FormattedString':
        return True
    value = bound_value(path, argument.value)
    if value is None:
        return False
    return (
        isSimpleString(value)
        or isInteger(value)
        or isFloat(value)
        or (isName(value) and value.value in CONSTANTS)
        or type_of(value) == 'FormattedString'
        or compare(value, 'montag(__a)')
        or compare(value, '__a.join(__b)')
    )


def is_constant(path, argument, names):
    """One of the constants, or a name that is assigned one of them."""
    value = bound_value(path, argument.value) or argument.value
    return isName(value) and value.value in names
