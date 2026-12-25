from splin import template
from splin.operator import (
    compare,
    createTypeChecker,
    get_template_values,
    references,
    remove,
    replace_with,
    scope_of,
)
from splin.types import isAttribute, isCall

LIST = '[*__s[:__i], *__new, *__s[__i + 1 :]]'
STEPS = 2
FIRST = ord('a')


def report(path):
    if isCall(path.node):
        return "Use 'operator.replace_with_multiple()' instead of 'path.replace_with_multiple()'"
    return "Use 'replace_with_multiple()' to splice statements"


def include():
    return ['Assign', 'Call']


def filter(path):
    if isCall(path.node):
        return _is_method(path)
    return bool(_found(path))


def fix(path):
    if isCall(path.node):
        _to_operator(path)
        return
    values, previous = _found(path)
    variables = {'__new': values['__new']}
    call = template('replace_with_multiple(path, __new)', variables, statement=True)
    block = path.parent.parent
    for line in previous:
        remove(block.get(f'body.{line}'))
    replace_with(path.parent, call)


def _is_method(path):
    func = path.node.func
    return (
        isAttribute(func)
        and func.attr.value == 'replace_with_multiple'
        and not compare(func.value, 'operator')
    )


def _to_operator(path):
    args = [path.node.func.value, *(argument.value for argument in path.node.args)]
    variables = {f'__{chr(FIRST + index)}': argument for index, argument in enumerate(args)}
    text = ', '.join(variables)
    replace_with(path, template(f'replace_with_multiple({text})', variables))


def _spliced(node):
    """'[*statements[:index], *new, *statements[index + 1 :]]' in 'path.parent.node.body'."""
    if len(node.targets) != 1 or not compare(node.targets[0].target, 'path.parent.node.body'):
        return None
    return get_template_values(node.value, LIST)


def _found(path):
    values = _spliced(path.node)
    if not values:
        return None
    line = path.parent
    statements = list(line.parent.node.body)
    index = statements.index(line.node)
    if index < STEPS:
        return None
    first, second = statements[index - 2], statements[index - 1]
    if not _source(first, values['__s'], 'path.parent.node.body'):
        return None
    if not _source(second, values['__i'], f'{values["__s"].value}.index(path.node)'):
        return None
    scope = scope_of(path)
    uses = len(references(scope, values['__s'].value)), len(references(scope, values['__i'].value))
    return (values, (index - 1, index - 2)) if uses == (3, 2) else None


isSingleAssign = createTypeChecker(
    [
        ('-: -> !SimpleStatementLine',),
        ('-: body.length', '!=', 1),
        ('+: body.0 -> Assign',),
    ]
)


def _source(line, name, text):
    if not isSingleAssign(line):
        return False
    assign = line.body[0]
    target = assign.targets[0].target
    return getattr(target, 'value', None) == name.value and compare(assign.value, text)
