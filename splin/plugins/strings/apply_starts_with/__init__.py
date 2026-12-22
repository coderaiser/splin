from splin import template
from splin.operator import replace_with
from splin.plugins.strings._string import is_string
from splin.types import (
    isInteger,
    isMinus,
    isName,
    isNotEqual,
    isSimpleString,
    isSlice,
    isSubscript,
    isUnaryOperation,
    type_of,
)


def _method(node):
    """'startswith' of 's[:2] == 'ab'', and 'endswith' of 's[-2:] == 'ab''."""
    value = node.left
    if not isSubscript(value) or not isName(value.value) or len(value.slice) != 1:
        return None
    index = value.slice[0].slice
    if not isSlice(index) or index.step or len(node.comparisons) != 1:
        return None
    target = node.comparisons[0]
    text = target.comparator
    if type_of(target.operator) not in ('Equal', 'NotEqual') or not isSimpleString(text):
        return None
    size = len(text.evaluated_value)
    if not index.lower and isInteger(index.upper) and int(index.upper.value) == size:
        return 'startswith'
    lower = index.lower
    if index.upper or not isUnaryOperation(lower) or not isMinus(lower.operator):
        return None
    return 'endswith' if int(lower.expression.value) == size else None


def report(path):
    return f"Use '{_method(path.node)}()' instead of the slice"


def include():
    return ['Comparison']


def filter(path):
    return bool(_method(path.node)) and is_string(path, path.node.left.value.value)


def fix(path):
    node = path.node
    target = node.comparisons[0]
    sign = 'not ' if isNotEqual(target.operator) else ''
    variables = {'__a': node.left.value, '__b': target.comparator}
    replace_with(path, template(f'{sign}__a.{_method(node)}(__b)', variables))
