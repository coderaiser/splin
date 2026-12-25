from splin import template
from splin.operator import compare, get_binding
from splin.types import isAssign, isAttribute, isCall, isList, isName

ORDER = ('t.called_before(__a, __b)', 't.called_after(__a, __b)')
ARRAY = 't.called_in_order(__a)'


def report():
    return "'stub().with_name()' should be used"


def traverse(*, push):
    def visit(path):
        if any(True for _ in _unnamed(path)):
            push(path)

    return {'Call': visit}


def fix(path):
    for name, assign in list(_unnamed(path)):
        assign.value = template(f"__a.with_name('{name}')", {'__a': assign.value})


def _stubs(node):
    values = [argument.value for argument in node.args]
    if any(compare(node, template) for template in ORDER):
        return values
    if compare(node, ARRAY) and isList(values[0]):
        return [element.value for element in values[0].elements]
    return []


def _unnamed(path):
    for stub in _stubs(path.node):
        if not isName(stub):
            continue
        binding = get_binding(path, stub.value)
        if not binding or not isAssign(binding.path.node):
            continue
        assign = binding.path.node
        if _is_unnamed_stub(assign.value):
            yield stub.value, assign


def _is_unnamed_stub(value):
    while isCall(value) and isAttribute(value.func):
        if value.func.attr.value == 'with_name':
            return False
        value = value.func.value
    return isCall(value) and isName(value.func) and value.func.value == 'stub'
