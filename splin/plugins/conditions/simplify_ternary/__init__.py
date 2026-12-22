from splin import template
from splin.operator import get_binding, replace_with
from splin.types import is_name, type_of

PLAIN = ('Attribute', 'Call', 'Dict', 'Float', 'Integer', 'List', 'Name', 'SimpleString', 'Tuple')


def report():
    return 'Simplify the ternary'


def include():
    return ['IfExp']


def _dotted(node):
    if is_name(node):
        return node.value
    if type_of(node) != 'Attribute':
        return None
    value = _dotted(node.value)
    return f'{value}.{node.attr.value}' if value else None


def _flags(node):
    return getattr(node.body, 'value', None), getattr(node.orelse, 'value', None)


def _replacement(path):
    node = path.node
    flags = _flags(node)
    if flags == ('True', 'False'):
        return None if get_binding(path, 'bool') else template('bool(__a)', {'__a': node.test})
    if flags == ('False', 'True'):
        is_plain = type_of(node.test) in PLAIN
        return template('not __a', {'__a': node.test}) if is_plain else None
    name = _dotted(node.test)
    if not name or name != _dotted(node.body) or type_of(node.orelse) not in PLAIN:
        return None
    return template('__a or __b', {'__a': node.test, '__b': node.orelse})


def filter(path):
    return _replacement(path) is not None


def fix(path):
    replace_with(path, _replacement(path))
