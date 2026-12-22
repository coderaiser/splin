from splin import template
from splin.operator import replace_with
from splin.types import is_name, type_of


def _parts(node, operator):
    """'a', 'b' and 'c' of 'a or b or c'."""
    if type_of(node) == 'BooleanOperation' and type_of(node.operator) == operator:
        return [*_parts(node.left, operator), *_parts(node.right, operator)]
    return [node]


def _is_inner(path, operator):
    parent = path.parent.node
    return type_of(parent) == 'BooleanOperation' and type_of(parent.operator) == operator


def _dotted(node):
    if is_name(node):
        return node.value
    if type_of(node) != 'Attribute':
        return None
    value = _dotted(node.value)
    return f'{value}.{node.attr.value}' if value else None


ARGUMENTS = 2
BUILTINS = ('bool', 'bytes', 'dict', 'float', 'int', 'list', 'set', 'str', 'tuple')


def report():
    return "Merge 'isinstance()' calls"


def include():
    return ['BooleanOperation']


def _is_class(node):
    """A name as 'TYPES' can be a tuple, that has no '|'."""
    name = _dotted(node)
    if not name:
        return False
    last = name.rpartition('.')[2]
    return name in BUILTINS or (last[0].isupper() and not last.isupper())


def _is_check(node):
    if type_of(node) != 'Call' or not is_name(node.func) or node.func.value != 'isinstance':
        return False
    if len(node.args) != ARGUMENTS:
        return False
    return bool(_dotted(node.args[0].value)) and _is_class(node.args[1].value)


def filter(path):
    if type_of(path.node.operator) != 'Or' or _is_inner(path, 'Or'):
        return False
    parts = _parts(path.node, 'Or')
    if not all(_is_check(part) for part in parts):
        return False
    return len({_dotted(part.args[0].value) for part in parts}) == 1


def fix(path):
    parts = _parts(path.node, 'Or')
    kinds = [part.args[1].value for part in parts]
    variables = {'__a': parts[0].args[0].value, **{f'__k{i}': kind for i, kind in enumerate(kinds)}}
    union = ' | '.join(f'__k{i}' for i in range(len(kinds)))
    replace_with(path, template(f'isinstance(__a, {union})', variables))
