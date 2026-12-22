from splin.types import isDict, isFloat, isInteger, isList, isName, isSimpleString, isTuple

CONSTANTS = ('None', 'True', 'False')


def is_primitive(argument):
    value = argument.value
    return (
        isSimpleString(value)
        or isInteger(value)
        or isFloat(value)
        or (isName(value) and value.value in CONSTANTS)
    )


def is_collection(argument):
    value = argument.value
    return isList(value) or isDict(value) or isTuple(value)


def is_not_ok_sentinel(argument):
    value = argument.value
    if isName(value) and value.value in ('None', 'False'):
        return True
    return isSimpleString(value) and value.evaluated_value == ''
