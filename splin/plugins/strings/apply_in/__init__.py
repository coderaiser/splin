from splin import template
from splin.operator import replace_with
from splin.plugins.strings._string import is_string
from splin.types import (
    is_attribute,
    is_call,
    is_integer,
    is_minus,
    is_name,
    is_simple_string,
    is_unary_operation,
    type_of,
)


def report():
    return "Use 'in' instead of 'find()'"


def include():
    return ['Comparison']


def _operator(node):
    """'in' for '!= -1' and '>= 0', 'not in' for '== -1'."""
    if len(node.comparisons) != 1:
        return None
    target = node.comparisons[0]
    kind, value = type_of(target.operator), target.comparator
    if is_unary_operation(value) and is_minus(value.operator):
        is_one = is_integer(value.expression) and value.expression.value == '1'
        return {'NotEqual': 'in', 'Equal': 'not in'}.get(kind) if is_one else None
    is_zero = is_integer(value) and value.value == '0'
    return 'in' if is_zero and kind == 'GreaterThanEqual' else None


def filter(path):
    node = path.node
    call = node.left
    if not is_call(call) or not is_attribute(call.func) or not _operator(node):
        return False
    text = call.func.value
    if call.func.attr.value != 'find' or len(call.args) != 1 or not is_name(text):
        return False
    part = call.args[0].value
    is_part = is_simple_string(part) or (is_name(part) and is_string(path, part.value))
    return is_part and is_string(path, text.value)


def fix(path):
    call = path.node.left
    variables = {'__a': call.args[0].value, '__b': call.func.value}
    replace_with(path, template(f'__a {_operator(path.node)} __b', variables))
