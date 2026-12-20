from splin.operator import get_template_values, remove
from splin.types import is_dict, is_lambda, is_name


def report():
    return "Avoid useless 'match'"


def _is_useless(element):
    value = getattr(element, 'value', None)
    if value is None or getattr(element, 'key', None) is None or not is_lambda(value):
        return False
    return is_name(value.body) and value.body.value == 'True'


def _match_dict(statement):
    function = get_template_values(statement, 'def match():\n    __body')
    if function is None:
        return None
    last = len(function['__body']) - 1
    returned = get_template_values(function['__body'][last], 'return __a')
    if returned is None or not is_dict(returned['__a']):
        return None
    return last, returned['__a']


def traverse(*, push):
    def visit(module):
        for index, statement in enumerate(module.node.body):
            found = _match_dict(statement)
            if found is None:
                continue
            last, node = found
            useless = [i for i, element in enumerate(node.elements) if _is_useless(element)]
            function = module.get(f'body.{index}')
            if len(useless) == len(node.elements):
                push(function)
                continue
            elements = function.get(f'body.body.{last}.body.0.value.elements')
            for i in useless:
                push(elements.get(str(i)))

    return {'Module': visit}


def fix(path):
    remove(path)
