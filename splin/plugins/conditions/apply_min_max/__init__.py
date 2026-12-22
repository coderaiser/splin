from splin import template
from splin.operator import get_binding, replace_with
from splin.types import (
    is_float,
    is_indented_block,
    is_integer,
    is_name,
    is_simple_statement_line,
    type_of,
)


def _value(node):
    is_plain = is_name(node) or is_integer(node) or is_float(node)
    return node.value if is_plain else None


def _assigned(node):
    """'a, b' of the only line 'a = b' of the body."""
    body = node.body
    if node.orelse or not is_indented_block(body) or len(body.body) != 1:
        return None
    line = body.body[0]
    if not is_simple_statement_line(line) or len(line.body) != 1:
        return None
    assign = line.body[0]
    if type_of(assign) != 'Assign' or len(assign.targets) != 1:
        return None
    target, value = assign.targets[0].target, assign.value
    return (target, value) if is_name(target) and _value(value) is not None else None


def _found(node):
    """'min, a, b' of 'if a > b: a = b'."""
    test, assigned = node.test, _assigned(node)
    if not assigned or type_of(test) != 'Comparison' or len(test.comparisons) != 1:
        return None
    target, value = assigned
    sign = type_of(test.comparisons[0].operator)
    pair = (_value(test.left), _value(test.comparisons[0].comparator))
    is_forward = pair == (target.value, _value(value))
    if sign not in ('GreaterThan', 'LessThan'):
        return None
    if not is_forward and pair != (_value(value), target.value):
        return None
    kind = 'min' if (sign == 'GreaterThan') == is_forward else 'max'
    return kind, target, value


def report(path):
    return f"Use '{_found(path.node)[0]}()' instead of the condition"


def include():
    return ['If']


def filter(path):
    found = _found(path.node)
    if not found or type_of(path.parent.node) == 'If':
        return False
    return not get_binding(path, found[0])


def fix(path):
    kind, target, value = _found(path.node)
    variables = {'__a': target, '__b': value}
    statement = template(f'{target.value} = {kind}(__a, __b)', variables, statement=True)
    statement.leading_lines = path.node.leading_lines
    replace_with(path, statement)
