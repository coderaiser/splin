from splin.operator import createTypeChecker
from splin.types import isFloat, isInteger, isName, isSimpleString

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
