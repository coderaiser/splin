import json
from functools import partial

from splin.operator import compare_any, syntax_error, template_variables
from splin.plugins.splin._returned_dict import returned_dict
from splin.types import isSimpleString


def report(path):
    return _error(path.node)


def traverse(*, push):
    return {'Module': partial(_visit_module, push)}


def _visit_module(push, module):
    if _has_match(module.node.body):
        return
    for index, statement in enumerate(module.node.body):
        found = returned_dict(statement, 'replace')
        if found is None:
            continue
        last, node = found
        elements = module.get(f'body.{index}.body.body.{last}.body.0.value.elements')
        for i, element in enumerate(node.elements):
            if _is_entry(element) and _error(element) is not None:
                push(elements.get(str(i)))


def _is_entry(element):
    key = getattr(element, 'key', None)
    return key is not None and isSimpleString(key) and isSimpleString(element.value)


def _unlinked(key, value):
    names = template_variables(key)
    if all(name in names for name in template_variables(value)):
        return None
    pair = ' -> '.join(json.dumps(template_variables(text)) for text in (key, value))
    return f'Looks like template values not linked: {pair}'


def _error(element):
    key, value = element.key.evaluated_value, element.value.evaluated_value
    return syntax_error(f'{key}\n') or syntax_error(f'{value}\n') or _unlinked(key, value)


def _has_match(statements):
    return any(
        compare_any(statement, ['def match():\n    __body', 'match = __a'])
        for statement in statements
    )
