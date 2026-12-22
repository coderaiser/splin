from splin import template
from splin.operator import remove, replace_with, scope_of
from splin.operator import traverse as walk
from splin.plugins.for_in._index import count, element, length_of
from splin.types import (
    is_add_assign,
    is_comparison,
    is_indented_block,
    is_less_than,
    is_name,
    is_simple_statement_line,
    type_of,
)

SHORTEST = 2


def report():
    return "Use 'for' instead of 'while'"


def include():
    return ['While']


def _small(line, kind):
    is_single = is_simple_statement_line(line) and len(line.body) == 1
    return line.body[0] if is_single and type_of(line.body[0]) == kind else None


def _condition(test):
    """'i' and 'items' of 'i < len(items)'."""
    if not is_comparison(test) or len(test.comparisons) != 1 or not is_name(test.left):
        return None
    target = test.comparisons[0]
    items = length_of(target.comparator)
    return (test.left.value, items) if is_less_than(target.operator) and items else None


def _is_step(line, name):
    step = _small(line, 'AugAssign')
    if not step or not is_add_assign(step.operator):
        return False
    return step.target.value == name and getattr(step.value, 'value', None) == '1'


def _is_start(line, name):
    assign = _small(line, 'Assign')
    if not assign or len(assign.targets) != 1:
        return False
    target = assign.targets[0].target
    return is_name(target) and target.value == name and getattr(assign.value, 'value', None) == '0'


def _found(path):
    loop = path.node
    found = _condition(loop.test)
    if not found or loop.orelse or not is_indented_block(loop.body):
        return None
    name, items = found
    found_line = element(path)
    body = loop.body.body
    if not found_line or len(body) < SHORTEST or not _is_step(body[-1], name):
        return None
    _, used, index = found_line
    statements = path.parent.node.body
    position = next(i for i, statement in enumerate(statements) if statement == loop)
    if not position or not _is_start(statements[position - 1], name):
        return None
    jumps = []
    walk(path, {'Continue': jumps.append})
    uses = count(path, name), count(scope_of(path), name), count(path, items.value)
    is_same = used.value == items.value and index.value == name
    return (position - 1, found_line) if is_same and not jumps and uses == (3, 4, 2) else None


def filter(path):
    return bool(_found(path))


def fix(path):
    position, (item, items, _) = _found(path)
    start = path.parent.get(f'body.{position}')
    body = list(path.node.body.body)[1:-1]
    loop = template('for __a in __b:\n    pass\n', {'__a': item, '__b': items}, statement=True)
    if body:
        block = loop.body
        block.body = body
        loop.body = block
    loop.leading_lines = start.node.leading_lines
    remove(start)
    replace_with(path, loop)
