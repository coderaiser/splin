from splin import template
from splin.operator import compare, get_template_values, remove, replace_with

IMPORT = 'from splin.operator import declare'
ATTRIBUTES = ('report', 'traverse', 'fix')


def report():
    return "Use 'Declarator' instead of 'operator.declare()'"


def traverse(*, push):
    def visit(module):
        if _plan(module.node.body) is not None:
            push(module)

    return {'Module': visit}


def fix(module):
    statements = module.node.body
    index, found, declarations = _plan(statements)
    target, doomed = _targets(statements, index, found)
    replacement = template('def declare():\n    return __a', {'__a': declarations}, statement=True)
    replace_with(module.get(f'body.{target}'), replacement)
    for position in doomed:
        remove(module.get(f'body.{position}'))


def _index(statements, template_code):
    for index, statement in enumerate(statements):
        if compare(statement, template_code):
            return index
    return None


def _plan(statements):
    for index, statement in enumerate(statements):
        values = get_template_values(statement, '__rule = declare(__a)')
        if values is None:
            continue
        name = values['__rule'].value
        codes = [IMPORT, *(f'{attribute} = {name}.{attribute}' for attribute in ATTRIBUTES)]
        found = [_index(statements, code) for code in codes]
        if None not in found:
            return index, found, values['__a']
    return None


def _targets(statements, index, found):
    first = next(position for position in range(len(statements)) if position not in found)
    if first == index:
        return found[0], [index, *found[1:]]
    statements[first].leading_lines = statements[0].leading_lines
    return index, found
