from splin.operator import get_template_values
from splin.types import is_dict, is_simple_string


def report():
    return "Looks like 'match()' template absent in 'replace()'"


def _keys(statement, name):
    function = get_template_values(statement, f'def {name}():\n    __body')
    if function is None:
        return None
    returned = get_template_values(function['__body'][-1], 'return __a')
    if returned is None or not is_dict(returned['__a']):
        return None
    keys = []
    for element in returned['__a'].elements:
        key = getattr(element, 'key', None)
        if key is None or not is_simple_string(key):
            return None
        keys.append(key.evaluated_value)
    return keys


def _find(statements, name):
    for index, statement in enumerate(statements):
        keys = _keys(statement, name)
        if keys is not None:
            return index, keys
    return None, None


def traverse(*, push):
    def visit(module):
        statements = module.node.body
        index, match_keys = _find(statements, 'match')
        _, replace_keys = _find(statements, 'replace')
        if replace_keys is not None and not set(match_keys or []) <= set(replace_keys):
            push(module.get(f'body.{index}'))

    return {'Module': visit}


def fix(_path):
    return None
