from splin import template
from splin.operator import compare, insert_after, replace_with
from splin.plugins.splin._returned_dict import returned_dict
from splin.types import is_simple_string

FIX = 'def fix(path):\n    pass'
INCLUDE = 'def include():\n    return [__a]'


def report():
    return "Use 'includer' instead of 'replacer'"


def _is_same(element):
    key = getattr(element, 'key', None)
    value = getattr(element, 'value', None)
    if key is None or not is_simple_string(key) or not is_simple_string(value):
        return False
    return key.evaluated_value == value.evaluated_value


def _keys(statement):
    found = returned_dict(statement, 'replace')
    if found is None or found[0] != 0:
        return None
    elements = found[1].elements
    if not elements or not all(_is_same(element) for element in elements):
        return None
    return [element.key for element in elements]


def traverse(*, push):
    def visit(module):
        for index, statement in enumerate(module.node.body):
            if _keys(statement) is not None:
                push(module.get(f'body.{index}'))

    return {'Module': visit}


def _has_fix(statements):
    return any(compare(statement, 'def fix(__a):\n    __body') for statement in statements)


def fix(path):
    include = template(INCLUDE, {'__a': _keys(path.node)}, statement=True)
    if _has_fix(path.parent.node.body):
        return replace_with(path, include)
    replace_with(path, template(FIX, statement=True))
    return insert_after(path, include)
