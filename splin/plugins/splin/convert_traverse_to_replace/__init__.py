from splin.operator import get_template_values
from splin.plugins.splin._has_fix import has_fix
from splin.plugins.splin._to_function import is_top_level
from splin.types import is_dict, is_simple_string

TRAVERSE = 'def traverse():\n    __body'
TRAVERSE_WITH_OPTIONS = 'def traverse(*, options):\n    __body'


def report():
    return "Use 'replace' instead of 'traverse' when it only replaces templates"


def _is_string(node):
    return is_simple_string(node) and isinstance(node.evaluated_value, str)


def _is_template(element):
    key = getattr(element, 'key', None)
    value = getattr(element, 'value', None)
    if key is None or not _is_string(key) or not _is_string(value):
        return False
    return not key.evaluated_value.isidentifier()


def _only_templates(variables, path):
    if not is_top_level(path) or has_fix(path):
        return False
    returned = get_template_values(variables['__body'][-1], 'return __a')
    if returned is None or not is_dict(returned['__a']):
        return False
    return all(_is_template(element) for element in returned['__a'].elements)


def match():
    return {
        TRAVERSE: _only_templates,
        TRAVERSE_WITH_OPTIONS: _only_templates,
    }


def replace():
    return {
        TRAVERSE: 'def replace():\n    __body',
        TRAVERSE_WITH_OPTIONS: 'def replace(*, options):\n    __body',
    }
