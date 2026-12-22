from splin import template
from splin.operator import references, remove, replace_with, scope_of
from splin.operator import traverse as walk
from splin.plugins.for_in._index import count, element, length_of, range_of
from splin.types import isName


def report():
    return "Use 'enumerate()' instead of 'range(len())'"


def include():
    return ['For']


def filter(path):
    loop = path.node
    items = length_of(range_of(loop))
    found_line = items and element(path)
    if not found_line:
        return False
    _, found, index = found_line
    name = loop.target.value
    if found.value != items.value or index.value != name:
        return False
    body = path.get('body')
    used_more = count(body, name) > 1 or count(scope_of(path), name) > count(path, name)
    return used_more and count(body, items.value) == 1 and not _is_assigned(body, name)


def fix(path):
    item, items, index = element(path)
    line = path.get('body.body.0')
    head = template(
        'for __a, __b in enumerate(__c):\n    pass\n',
        {
            '__a': index,
            '__b': item,
            '__c': items,
        },
        statement=True,
    )
    path.node.target = head.target
    path.node.iter = head.iter
    if len(path.node.body.body) > 1:
        remove(line)
        return

    replace_with(line.get('body.0'), template('pass', statement=True).body[0])


def _is_assigned(body, name):
    augmented = []

    def visit(use):
        target = use.node.target
        augmented.append(isName(target) and target.value == name)

    walk(body, {'AugAssign': visit})
    return any(augmented) or count(body, name) != len(references(body, name))
