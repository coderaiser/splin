from splin import template
from splin.operator import remove, replace_with, scope_of
from splin.plugins.for_in._index import count, length_of, range_of
from splin.types import (
    isAssign,
    isIndentedBlock,
    isName,
    isSimpleStatementLine,
    isSubscript,
)

HEAD = 2


def report():
    return "Use 'zip()' instead of the index"


def include():
    return ['For']


def filter(path):
    found = _elements(path)
    if not found:
        return False
    body = path.get('body')
    name = path.node.target.value
    lists = [items.value for _, items in found]
    if lists[0] == lists[1] or count(body, name) != HEAD:
        return False
    if any(count(body, items) != 1 for items in lists):
        return False
    return count(scope_of(path), name) == count(path, name)


def fix(path):
    (x, xs), (y, ys) = _elements(path)
    variables = {'__a': x, '__b': y, '__c': xs, '__d': ys}
    text = 'for __a, __b in zip(__c, __d, strict=True):\n    pass\n'
    head = template(text, variables, statement=True)
    lines = list(path.node.body.body)
    path.node.target = head.target
    path.node.iter = head.iter
    remove(path.get('body.body.0'))
    second = path.get('body.body.1')
    if len(lines) > HEAD:
        remove(second)
        return

    replace_with(second.get('body.0'), template('pass', statement=True).body[0])


def _element(line, index):
    """'x' and 'xs' of 'x = xs[i]'."""
    if not isSimpleStatementLine(line) or len(line.body) != 1:
        return None
    assign = line.body[0]
    if not isAssign(assign) or len(assign.targets) != 1:
        return None
    item, value = assign.targets[0].target, assign.value
    if not isName(item) or not isSubscript(value) or len(value.slice) != 1:
        return None
    used = getattr(value.slice[0].slice, 'value', None)
    if not isName(value.value) or not used or not isName(used) or used.value != index:
        return None
    return item, value.value


def _elements(path):
    items = length_of(range_of(path.node))
    body = path.node.body
    if not items or not isIndentedBlock(body) or len(body.body) < HEAD:
        return None
    name = path.node.target.value
    found = [_element(line, name) for line in body.body[:HEAD]]
    if not all(found) or found[0][1].value != items.value:
        return None
    return found
