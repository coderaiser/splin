from splin import template
from splin.operator import createTypeChecker, remove
from splin.types import isIf, isName, isNot, isSimpleStatementLine, isUnaryOperation, type_of


def report():
    return 'Remove the condition that the loop already checks'


def include():
    return ['While']


def filter(path):
    name = _tested(path.node.test)
    if not name or not hasBlock(path):
        return False
    first = path.node.body.body[0]
    if not isIf(first) or first.orelse or not isUnaryOperation(first.test):
        return False
    is_not = isNot(first.test.operator) and isName(first.test.expression)
    if not is_not or first.test.expression.value != name:
        return False
    body = first.body.body
    return len(body) == 1 and type_of(body[0]) != 'Break' and _is_break(body[0])


def fix(path):
    body = path.node.body
    if len(body.body) == 1:
        body.body = [template('pass', statement=True)]
        return
    remove(path.get('body.body.0'))


def _tested(test):
    if type_of(test) == 'NamedExpr':
        return test.target.value
    return test.value if isName(test) else None


def _is_break(line):
    return isSimpleStatementLine(line) and [type_of(s) for s in line.body] == ['Break']


hasBlock = createTypeChecker(
    [
        '+: node.body -> IndentedBlock',
    ]
)
