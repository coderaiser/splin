from splin.operator import replace_with
from splin.plugins.splin._returned_dict import returned_dict
from splin.types import is_lambda, is_simple_string


def report():
    return 'Simplify replace template'


def _is_template(element):
    value = getattr(element, 'value', None)
    if value is None or getattr(element, 'key', None) is None or not is_lambda(value):
        return False
    return is_simple_string(value.body)


def traverse(*, push):
    def visit(module):
        for index, statement in enumerate(module.node.body):
            found = returned_dict(statement, 'replace')
            if found is None:
                continue
            last, node = found
            elements = module.get(f'body.{index}.body.body.{last}.body.0.value.elements')
            for i, element in enumerate(node.elements):
                if _is_template(element):
                    push(elements.get(f'{i}.value'))

    return {'Module': visit}


def fix(path):
    replace_with(path, path.node.body)
