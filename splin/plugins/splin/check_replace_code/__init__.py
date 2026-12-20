import json

from splin.operator import compare, syntax_error, template_variables
from splin.plugins.splin._returned_dict import returned_dict
from splin.types import is_simple_string


def report(path):
    return _error(path.node)


def _is_entry(element):
    key = getattr(element, 'key', None)
    return key is not None and is_simple_string(key) and is_simple_string(element.value)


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
        compare(statement, 'def match():\n    __body') or compare(statement, 'match = __a')
        for statement in statements
    )


def traverse(*, push):
    def visit(module):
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

    return {'Module': visit}
