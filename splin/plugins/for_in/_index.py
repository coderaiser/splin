from splin import template
from splin.operator import remove, replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import (
    is_assign,
    is_call,
    is_indented_block,
    is_index,
    is_name,
    is_simple_statement_line,
    is_subscript,
)


def count(path, name):
    found = []
    walk(path, {'Name': lambda use: found.append(use.node.value == name)})
    return sum(found)


def element(path):
    """'x, xs, i' of the first line 'x = xs[i]'."""
    body = path.node.body
    if not is_indented_block(body) or not is_simple_statement_line(body.body[0]):
        return None
    statements = body.body[0].body
    if len(statements) != 1 or not is_assign(statements[0]):
        return None
    assign = statements[0]
    value = assign.value
    if len(assign.targets) != 1 or not is_subscript(value) or len(value.slice) != 1:
        return None
    item, items, index = assign.targets[0].target, value.value, value.slice[0].slice
    if not (is_name(item) and is_name(items) and is_index(index)):
        return None
    return (item, items, index.value) if is_name(index.value) else None


def range_of(loop):
    """The only argument of 'range()'."""
    call = loop.iter
    is_range = is_call(call) and is_name(call.func) and call.func.value == 'range'
    if not is_range or len(call.args) != 1 or not is_name(loop.target):
        return None
    return call.args[0].value


def length_of(node):
    is_len = node is not None and is_call(node) and is_name(node.func)
    if not is_len or node.func.value != 'len' or len(node.args) != 1:
        return None
    return node.args[0].value if is_name(node.args[0].value) else None


def is_element_of(path, items):
    """Is the index used for nothing but 'x = items[index]' on the first line?"""
    found_line = element(path)
    if not found_line:
        return False
    _, found, index = found_line
    name = path.node.target.value
    if found.value != items.value or index.value != name:
        return False
    body = path.get('body')
    scope = scope_of(path)
    return (
        count(body, name) == 1
        and count(body, items.value) == 1
        and count(scope, name) == count(path, name)
    )


def replace_loop(path):
    item, items, _ = element(path)
    line = path.get('body.body.0')
    replace_with(path.get('target'), item)
    replace_with(path.get('iter'), items)
    if len(path.node.body.body) > 1:
        remove(line)
    else:
        replace_with(line.get('body.0'), template('pass', statement=True).body[0])
