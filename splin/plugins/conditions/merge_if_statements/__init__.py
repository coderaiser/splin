from splin import template
from splin.types import isBooleanOperation, isIf, isIndentedBlock, isOr, type_of

LOOSE = ('IfExp', 'Lambda', 'NamedExpr')


def report():
    return "Merge nested 'if' statements"


def _inner(node):
    body = node.body
    if not isIndentedBlock(body) or len(body.body) != 1:
        return None
    inner = body.body[0]
    return inner if isIf(inner) else None


def include():
    return ['If']


def filter(path):
    node = path.node
    inner = _inner(node)
    if isIf(path.parent.node) or node.orelse or not inner or inner.orelse or inner.leading_lines:
        return False
    return _inner(inner) is None


def _is_loose(test):
    if isBooleanOperation(test):
        return isOr(test.operator)
    return type_of(test) in LOOSE


def _wrap(name, test):
    return f'({name})' if _is_loose(test) and not test.lpar else name


def fix(path):
    node = path.node
    inner = _inner(node)
    text = f'{_wrap("__a", node.test)} and {_wrap("__b", inner.test)}'
    node.test = template(text, {'__a': node.test, '__b': inner.test})
    node.body = inner.body
