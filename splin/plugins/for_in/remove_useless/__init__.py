from splin import template
from splin.operator import traverse as walk
from splin.types import is_element, is_indented_block, type_of


def report():
    return "Avoid useless 'for' over one item"


def include():
    return ['For']


def filter(path):
    loop = path.node
    items = loop.iter
    if type_of(items) not in ('List', 'Tuple') or len(items.elements) != 1:
        return False
    if not is_element(items.elements[0]) or loop.orelse or not is_indented_block(loop.body):
        return False
    jumps = []
    walk(path, dict.fromkeys(('Break', 'Continue'), jumps.append))
    return not jumps


def fix(path):
    loop = path.node
    variables = {'__a': loop.target, '__b': loop.iter.elements[0].value}
    assign = template('__a = __b', variables, statement=True)
    assign.leading_lines = loop.leading_lines
    statements = path.parent.node.body
    index = next(i for i, statement in enumerate(statements) if statement == loop)
    body = loop.body.body
    path.parent.node.body = [*statements[:index], assign, *body, *statements[index + 1 :]]
