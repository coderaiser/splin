from splin import template
from splin.operator import get_binding, remove, replace_with, scope_of
from splin.types import (
    is_class_def,
    is_indented_block,
    is_name,
    is_simple_statement_line,
    is_tuple,
    type_of,
)


def report(path):
    return f"Avoid useless variable '{path.node.target.value}' in 'for'"


def include():
    return ['For']


def _is_names(node):
    if is_tuple(node):
        return all(_is_names(element.value) for element in node.elements)
    return is_name(node)


def _unpacking(path):
    body = path.node.body
    if not is_indented_block(body) or not is_simple_statement_line(body.body[0]):
        return None
    statements = body.body[0].body
    if len(statements) != 1 or type_of(statements[0]) != 'Assign':
        return None
    return statements[0]


def filter(path):
    loop = path.node
    assign = _unpacking(path)
    if not assign or not is_name(loop.target) or is_class_def(scope_of(path).node):
        return False
    value = assign.value
    if len(assign.targets) != 1 or not is_name(value) or value.value != loop.target.value:
        return False
    if not _is_names(assign.targets[0].target):
        return False
    binding = get_binding(path, loop.target)
    return binding.constant and binding.references == 1


def fix(path):
    assign = _unpacking(path)
    line = path.get('body.body.0')
    replace_with(path.get('target'), assign.targets[0].target)
    if len(path.node.body.body) > 1:
        remove(line)
    else:
        replace_with(line.get('body.0'), template('pass', statement=True).body[0])
