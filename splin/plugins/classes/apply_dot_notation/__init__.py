import keyword

from splin import template
from splin.operator import get_binding, replace_with
from splin.types import is_name, is_simple_string, type_of

ARGUMENTS = 2


def report():
    return 'Use dot notation'


def include():
    return ['Call']


def filter(path):
    node = path.node
    if not is_name(node.func) or node.func.value != 'getattr' or len(node.args) != ARGUMENTS:
        return False
    value, attribute = (arg.value for arg in node.args)
    if type_of(value) not in ('Attribute', 'Call', 'Name') or not is_simple_string(attribute):
        return False
    name = attribute.evaluated_value
    is_plain = name.isidentifier() and not keyword.iskeyword(name) and not name.startswith('__')
    return is_plain and not get_binding(path, 'getattr')


def fix(path):
    value, attribute = (arg.value for arg in path.node.args)
    replace_with(path, template(f'__a.{attribute.evaluated_value}', {'__a': value}))
