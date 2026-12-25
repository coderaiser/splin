from splin import template
from splin.operator import compare, get_binding, insert_before
from splin.types import isDict, isExpr, isList

CALLS = ('t.called_with(__a, __b)', 't.called_with(__a, __b, __c)')


def report():
    return "Extract 'args' from 't.called_with()'"


def traverse(*, push):
    def visit(path):
        node = path.node
        if not any(compare(node, template) for template in CALLS):
            return
        is_statement = isExpr(path.parent.node) and _is_nested(node.args[1].value)
        if is_statement and not get_binding(path, 'args'):
            push(path)

    return {'Call': visit}


def fix(path):
    argument = path.node.args[1]
    statement = template('args = __a', {'__a': argument.value}, statement=True)
    argument.value = template('args')
    insert_before(path.parent.parent, statement)


def _is_nested(value):
    if not isList(value):
        return False
    return any(isDict(item.value) or isList(item.value) for item in value.elements)
