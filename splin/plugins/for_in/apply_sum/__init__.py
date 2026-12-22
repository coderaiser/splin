from splin import template
from splin.operator import get_binding, remove, replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import (
    is_add_assign,
    is_assign,
    is_aug_assign,
    is_function_def,
    is_if,
    is_indented_block,
    is_name,
    is_simple_statement_line,
)

BLOCKERS = ('Await', 'NamedExpr', 'Yield')


def report():
    return "Use 'sum()' instead of the loop"


def include():
    return ['For']


def _only(body):
    return body.body[0] if is_indented_block(body) and len(body.body) == 1 else None


def _count(path, name):
    found = []
    walk(path, {'Name': lambda use: found.append(use.node.value == name)})
    return sum(found)


def _added(loop):
    """The total, the value and the condition of 'total += value'."""
    statement = _only(loop.body)
    condition = None
    if statement and is_if(statement) and not statement.orelse:
        condition = statement.test
        statement = _only(statement.body)
    if not statement or not is_simple_statement_line(statement) or len(statement.body) != 1:
        return None
    add = statement.body[0]
    if not is_aug_assign(add) or not is_add_assign(add.operator):
        return None
    return (add.target.value, add.value, condition) if is_name(add.target) else None


def _start(path, name):
    """The position of 'name = 0' just before the loop."""
    statements = path.parent.node.body
    index = next(i for i, statement in enumerate(statements) if statement == path.node)
    line = statements[index - 1]
    if not index or not is_simple_statement_line(line) or len(line.body) != 1:
        return None
    assign = line.body[0]
    if not is_assign(assign) or len(assign.targets) != 1:
        return None
    target, value = assign.targets[0].target, assign.value
    is_zero = getattr(value, 'value', None) == '0'
    return index - 1 if is_zero and is_name(target) and target.value == name else None


def filter(path):
    loop = path.node
    found = _added(loop)
    if not found or loop.orelse or loop.asynchronous or not is_name(loop.target):
        return False
    scope = scope_of(path)
    if not is_function_def(scope.node) or _start(path, found[0]) is None:
        return False
    blockers = []
    walk(path, dict.fromkeys(BLOCKERS, blockers.append))
    item = loop.target.value
    is_local = _count(scope, item) == _count(path, item)
    return (
        not blockers and is_local and _count(path, found[0]) == 1 and not get_binding(path, 'sum')
    )


def fix(path):
    loop = path.node
    name, value, condition = _added(loop)
    start = path.parent.get(f'body.{_start(path, name)}')
    variables = {'__a': value, '__b': loop.target, '__c': loop.iter, '__d': condition}
    tail = ' if __d' if condition else ''
    total = template(f'sum(__a for __b in __c{tail})', variables)
    statement = template(f'{name} = __a', {'__a': total}, statement=True)
    statement.leading_lines = start.node.leading_lines
    remove(start)
    replace_with(path, statement)
