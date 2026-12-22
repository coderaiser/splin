from splin import template
from splin.operator import is_identical
from splin.types import is_if, type_of

LOOSE = ('IfExp', 'Lambda', 'NamedExpr')


def report():
    return "Merge 'if' and 'elif' with the same body"


def include():
    return ['If']


def filter(path):
    node = path.node
    other = node.orelse
    if not other or not is_if(other) or other.leading_lines:
        return False
    return is_identical(node.body, other.body)


def _wrap(name, test):
    return f'({name})' if type_of(test) in LOOSE and not test.lpar else name


def fix(path):
    node = path.node
    other = node.orelse
    text = f'{_wrap("__a", node.test)} or {_wrap("__b", other.test)}'
    node.test = template(text, {'__a': node.test, '__b': other.test})
    node.orelse = other.orelse
