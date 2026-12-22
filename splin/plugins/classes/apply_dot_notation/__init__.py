import keyword

from splin import template
from splin.operator import get_binding
from splin.types import is_simple_string, type_of


def report():
    return 'Use dot notation'


def _is_dot(variables, path):
    value, attribute = variables['__a'].value, variables['__b'].value
    if type_of(value) not in ('Attribute', 'Call', 'Name') or not is_simple_string(attribute):
        return False
    name = attribute.evaluated_value
    is_plain = name.isidentifier() and not keyword.iskeyword(name) and not name.startswith('__')
    return is_plain and not get_binding(path, 'getattr')


def _dot(variables, _path):
    name = variables['__b'].value.evaluated_value
    return template(f'__a.{name}', {'__a': variables['__a'].value})


def match():
    return {'getattr(__a, __b)': _is_dot}


def replace():
    return {'getattr(__a, __b)': _dot}
