from splin import template
from splin.operator import createTypeChecker
from splin.types import isIf, isIndentedBlock

LOOSE = ('IfExp', 'Lambda', 'NamedExpr')


def report():
    return "Merge nested 'if' statements"


def include():
    return ['If']


def fix(path):
    node = path.node
    inner = _inner(node)
    text = f'{_wrap("__a", node.test)} and {_wrap("__b", inner.test)}'
    node.test = template(text, {'__a': node.test, '__b': inner.test})
    node.body = inner.body


def _inner(node):
    body = node.body
    if not isIndentedBlock(body) or len(body.body) != 1:
        return None
    inner = body.body[0]
    return inner if isIf(inner) else None


_is_loose = createTypeChecker(
    [
        '+: -> IfExp',
        '+: -> Lambda',
        '+: -> NamedExpr',
        '-: -> !BooleanOperation',
        '+: operator -> Or',
    ]
)


def _wrap(name, test):
    return f'({name})' if _is_loose(test) and not test.lpar else name


def _has_extra(node):
    inner = _inner(node)
    return bool(inner.orelse or inner.leading_lines)


def _is_single_level(node):
    return _inner(_inner(node)) is None


filter = createTypeChecker(
    [
        ('-: parent.node -> If',),
        ('-: node.orelse -> +',),
        ('-: node -> !', _inner),
        ('-: node', _has_extra),
        ('+: node', _is_single_level),
    ]
)
