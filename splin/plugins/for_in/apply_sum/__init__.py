from splin import template
from splin.operator import createTypeChecker, get_binding, remove, replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import (
    isAddAssign,
    isAssign,
    isAugAssign,
    isFunctionDef,
    isIf,
    isIndentedBlock,
    isName,
    isSimpleStatementLine,
)

BLOCKERS = ('Await', 'NamedExpr', 'Yield')


def report():
    return "Use 'sum()' instead of the loop"


def include():
    return ['For']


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


def _only(body):
    return body.body[0] if isIndentedBlock(body) and len(body.body) == 1 else None


def _count(path, name):
    found = []
    walk(path, {'Name': lambda use: found.append(use.node.value == name)})
    return sum(found)


def _added(loop):
    """The total, the value and the condition of 'total += value'."""
    statement = _only(loop.body)
    condition = None
    if statement and isIf(statement) and not statement.orelse:
        condition = statement.test
        statement = _only(statement.body)
    if not statement or not isSimpleStatementLine(statement) or len(statement.body) != 1:
        return None
    add = statement.body[0]
    if not isAugAssign(add) or not isAddAssign(add.operator):
        return None
    return (add.target.value, add.value, condition) if isName(add.target) else None


def _start(path, name):
    """The position of 'name = 0' just before the loop."""
    statements = path.parent.node.body
    index = next(i for i, statement in enumerate(statements) if statement == path.node)
    line = statements[index - 1]
    if not index or not isSimpleStatementLine(line) or len(line.body) != 1:
        return None
    assign = line.body[0]
    if not isAssign(assign) or len(assign.targets) != 1:
        return None
    target, value = assign.targets[0].target, assign.value
    is_zero = getattr(value, 'value', None) == '0'
    return index - 1 if is_zero and isName(target) and target.value == name else None


def isOutsideFunction(path):
    return not isFunctionDef(scope_of(path).node)


def hasNoStart(path):
    return _start(path, _added(path.node)[0]) is None


def hasOwnSum(path):
    return bool(get_binding(path, 'sum'))


def isSafeLoop(path):
    name = _added(path.node)[0]
    blockers = []
    walk(path, dict.fromkeys(BLOCKERS, blockers.append))
    item = path.node.target.value
    is_local = _count(scope_of(path), item) == _count(path, item)
    return not blockers and is_local and _count(path, name) == 1


filter = createTypeChecker(
    [
        ('-: node -> !', _added),
        ('-: node.orelse -> +',),
        ('-: node.asynchronous -> +',),
        ('-: node.target -> !Name',),
        ('-', isOutsideFunction),
        ('-', hasNoStart),
        ('-', hasOwnSum),
        ('+', isSafeLoop),
    ]
)
