from splin import template
from splin.operator import createTypeChecker, is_identical
from splin.types import type_of

LOOSE = ('IfExp', 'Lambda', 'NamedExpr')


def report():
    return "Merge 'if' and 'elif' with the same body"


def include():
    return ['If']


def fix(path):
    node = path.node
    other = node.orelse
    text = f'{_wrap("__a", node.test)} or {_wrap("__b", other.test)}'
    node.test = template(text, {'__a': node.test, '__b': other.test})
    node.orelse = other.orelse


def _wrap(name, test):
    return f'({name})' if type_of(test) in LOOSE and not test.lpar else name


def _has_same_body(node):
    return is_identical(node.body, node.orelse.body)


filter = createTypeChecker(
    [
        ('-: node.orelse -> !If',),
        ('-: node.orelse.leading_lines -> +',),
        ('+: node', _has_same_body),
    ]
)
