from splin.operator import createTypeChecker, replace_with
from splin.plugins.splin._returned_dict import returned_dict


def report():
    return 'Simplify replace template'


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


_is_template = createTypeChecker(
    [
        '-: key -> -',
        '-: value -> !Lambda',
        '+: value.body -> SimpleString',
    ]
)
