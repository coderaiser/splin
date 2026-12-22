from splin import template
from splin.operator import get_binding, replace_with
from splin.types import is_name, type_of

USELESS = {
    'dict': ('Dict', 'DictComp'),
    'list': ('List', 'ListComp'),
    'set': ('List',),
    'tuple': ('Tuple',),
}


def report(path):
    return f"Remove useless '{path.node.func.value}()'"


def include():
    return ['Call']


def filter(path):
    node = path.node
    if not is_name(node.func) or node.func.value not in USELESS or len(node.args) != 1:
        return False
    arg = node.args[0]
    name = node.func.value
    if arg.star or arg.keyword or type_of(arg.value) not in USELESS[name]:
        return False
    if name == 'set' and not arg.value.elements:
        return False
    return not get_binding(path, name)


def fix(path):
    value = path.node.args[0].value
    if path.node.func.value != 'set':
        replace_with(path, value)
        return
    variables = {f'__e{i}': element.value for i, element in enumerate(value.elements)}
    replace_with(path, template(f'{{{", ".join(variables)}}}', variables))
