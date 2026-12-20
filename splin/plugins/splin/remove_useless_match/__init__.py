from splin.operator import remove
from splin.plugins.splin._returned_dict import returned_dict
from splin.types import is_lambda, is_name


def report():
    return "Avoid useless 'match'"


def _is_useless(element):
    value = getattr(element, 'value', None)
    if value is None or getattr(element, 'key', None) is None or not is_lambda(value):
        return False
    return is_name(value.body) and value.body.value == 'True'


def traverse(*, push):
    def visit(module):
        for index, statement in enumerate(module.node.body):
            found = returned_dict(statement, 'match')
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
