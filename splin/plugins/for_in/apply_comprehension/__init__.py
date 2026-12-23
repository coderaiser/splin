from splin import template
from splin.operator import createTypeChecker, remove, replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import (
    isAssign,
    isAttribute,
    isCall,
    isFunctionDef,
    isIf,
    isIndentedBlock,
    isList,
    isName,
    isSimpleStatementLine,
)

BLOCKERS = ('Await', 'NamedExpr', 'Yield')


def report():
    return "Use a comprehension instead of 'append()'"


def include():
    return ['For']


def fix(path):
    loop = path.node
    name, value, condition = _appended(loop)
    start = path.parent.get(f'body.{_start(path, name)}')
    variables = {'__a': value, '__b': loop.target, '__c': loop.iter, '__d': condition}
    tail = ' if __d' if condition else ''
    comprehension = template(f'[__a for __b in __c{tail}]', variables)
    statement = template(f'{name} = __a', {'__a': comprehension}, statement=True)
    statement.leading_lines = start.node.leading_lines
    remove(start)
    replace_with(path, statement)


def _only(body):
    """The only statement of the block."""
    return body.body[0] if isIndentedBlock(body) and len(body.body) == 1 else None


def _count(path, name):
    found = []
    walk(path, {'Name': lambda use: found.append(use.node.value == name)})
    return sum(found)


def _appended(loop):
    """The list, the value and the condition of 'list.append(value)'."""
    statement = _only(loop.body)
    condition = None
    if statement and isIf(statement) and not statement.orelse:
        condition = statement.test
        statement = _only(statement.body)
    if not statement or not isSimpleStatementLine(statement) or len(statement.body) != 1:
        return None
    call = getattr(statement.body[0], 'value', None)
    if not call or not isCall(call) or len(call.args) != 1 or call.args[0].star:
        return None
    func = call.func
    if not isAttribute(func) or func.attr.value != 'append' or not isName(func.value):
        return None
    return func.value.value, call.args[0].value, condition


def _start(path, name):
    """The position of 'name = []' just before the loop."""
    statements = path.parent.node.body
    index = next(i for i, statement in enumerate(statements) if statement == path.node)
    line = statements[index - 1]
    if not index or not isSimpleStatementLine(line) or len(line.body) != 1:
        return None
    assign = line.body[0]
    if not isAssign(assign) or len(assign.targets) != 1:
        return None
    target, value = assign.targets[0].target, assign.value
    is_empty = isList(value) and not value.elements
    return index - 1 if is_empty and isName(target) and target.value == name else None


def isOutsideFunction(path):
    return not isFunctionDef(scope_of(path).node)


def hasNoStart(path):
    return _start(path, _appended(path.node)[0]) is None


def isSafeLoop(path):
    name = _appended(path.node)[0]
    blockers = []
    walk(path, dict.fromkeys(BLOCKERS, blockers.append))
    item = path.node.target.value
    is_local = _count(scope_of(path), item) == _count(path, item)
    return not blockers and is_local and _count(path, name) == 1


filter = createTypeChecker(
    [
        ('-: node -> !', _appended),
        ('-: node.orelse -> +',),
        ('-: node.asynchronous -> +',),
        ('-: node.target -> !Name',),
        ('-', isOutsideFunction),
        ('-', hasNoStart),
        ('+', isSafeLoop),
    ]
)
