from splin import template
from splin.operator import replace_with, scope_of
from splin.operator import traverse as walk
from splin.types import is_integer, is_name, type_of


def report():
    return "Use a negative index instead of 'len()'"


def include():
    return ['Subscript']


def _dotted(node):
    if is_name(node):
        return node.value
    if type_of(node) != 'Attribute':
        return None
    value = _dotted(node.value)
    return f'{value}.{node.attr.value}' if value else None


def _is_mapping(path, name):
    """A key of a dict can be its length."""
    found = []

    def assign(use):
        targets = [_dotted(target.target) for target in use.node.targets]
        found.append(name in targets and type_of(use.node.value) in ('Dict', 'DictComp'))

    def param(use):
        kind = getattr(use.node.annotation, 'annotation', None)
        found.append(use.node.name.value == name and getattr(kind, 'value', None) == 'dict')

    walk(scope_of(path), {'Assign': assign, 'Param': param})
    return any(found)


def filter(path):
    node = path.node
    if len(node.slice) != 1 or type_of(node.slice[0].slice) != 'Index':
        return False
    index = node.slice[0].slice.value
    if type_of(index) != 'BinaryOperation' or type_of(index.operator) != 'Subtract':
        return False
    call, number = index.left, index.right
    if not is_integer(number) or number.value == '0' or type_of(call) != 'Call':
        return False
    if getattr(call.func, 'value', None) != 'len' or len(call.args) != 1:
        return False
    name = _dotted(node.value)
    return bool(name) and name == _dotted(call.args[0].value) and not _is_mapping(path, name)


def fix(path):
    index = path.node.slice[0].slice.value
    variables = {'__a': path.node.value}
    replace_with(path, template(f'__a[-{index.right.value}]', variables))
