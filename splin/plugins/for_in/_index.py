from splin import template
from splin.operator import remove, replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import (
    isAssign,
    isCall,
    isIndentedBlock,
    isIndex,
    isName,
    isSimpleStatementLine,
    isSubscript,
)


def count(path, name):
    found = []
    walk(path, {'Name': lambda use: found.append(use.node.value == name)})
    return sum(found)


def element(path):
    """'x, xs, i' of the first line 'x = xs[i]'."""
    body = path.node.body
    if not isIndentedBlock(body) or not isSimpleStatementLine(body.body[0]):
        return None
    statements = body.body[0].body
    if len(statements) != 1 or not isAssign(statements[0]):
        return None
    assign = statements[0]
    value = assign.value
    if len(assign.targets) != 1 or not isSubscript(value) or len(value.slice) != 1:
        return None
    item, items, index = assign.targets[0].target, value.value, value.slice[0].slice
    if not (isName(item) and isName(items) and isIndex(index)):
        return None
    return (item, items, index.value) if isName(index.value) else None


def range_of(loop):
    """The only argument of 'range()'."""
    call = loop.iter
    is_range = isCall(call) and isName(call.func) and call.func.value == 'range'
    if not is_range or len(call.args) != 1 or not isName(loop.target):
        return None
    return call.args[0].value


def length_of(node):
    is_len = node is not None and isCall(node) and isName(node.func)
    if not is_len or node.func.value != 'len' or len(node.args) != 1:
        return None
    return node.args[0].value if isName(node.args[0].value) else None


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
        return

    replace_with(line.get('body.0'), template('pass', statement=True).body[0])
