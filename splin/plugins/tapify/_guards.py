from splin.types import is_dict, is_float, is_integer, is_list, is_name, is_simple_string, is_tuple

CONSTANTS = ("None", "True", "False")


def is_primitive(argument):
    value = argument.value
    return (
        is_simple_string(value)
        or is_integer(value)
        or is_float(value)
        or (is_name(value) and value.value in CONSTANTS)
    )


def is_collection(argument):
    value = argument.value
    return is_list(value) or is_dict(value) or is_tuple(value)


def is_not_ok_sentinel(argument):
    value = argument.value
    if is_name(value) and value.value in ("None", "False"):
        return True
    return is_simple_string(value) and value.value in ('""', "''")
