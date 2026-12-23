from splin import template
from splin.operator import compare, createTypeChecker, insert_after, replace_with
from splin.plugins.splin._returned_dict import returned_dict

FIX = 'def fix(path):\n    pass'
INCLUDE = 'def include():\n    return [__a]'


def report():
    return "Use 'includer' instead of 'replacer'"


def traverse(*, push):
    def visit(module):
        for index, statement in enumerate(module.node.body):
            if _keys(statement) is not None:
                push(module.get(f'body.{index}'))

    return {'Module': visit}


def fix(path):
    include = template(INCLUDE, {'__a': _keys(path.node)}, statement=True)
    if _has_fix(path.parent.node.body):
        return replace_with(path, include)
    replace_with(path, template(FIX, statement=True))
    return insert_after(path, include)


def _keys(statement):
    found = returned_dict(statement, 'replace')
    if found is None or found[0] != 0:
        return None
    elements = found[1].elements
    if not elements or not all(isSame(element) for element in elements):
        return None
    return [element.key for element in elements]


def _has_fix(statements):
    return any(compare(statement, 'def fix(__a):\n    __body') for statement in statements)


def hasSameText(element):
    return element.key.evaluated_value == element.value.evaluated_value


isSame = createTypeChecker(
    [
        ('-: key -> -',),
        ('-: key -> !SimpleString',),
        ('-: value -> !SimpleString',),
        ('+', hasSameText),
    ]
)
