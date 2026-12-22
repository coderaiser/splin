from splin import template
from splin.operator import extract, is_simple, replace_with
from splin.types import is_boolean_operation, is_call, is_name, is_or, type_of


def _parts(node, operator):
    """'a', 'b' and 'c' of 'a or b or c'."""
    if is_boolean_operation(node) and type_of(node.operator) == operator:
        return [*_parts(node.left, operator), *_parts(node.right, operator)]
    return [node]


def _is_inner(path, operator):
    parent = path.parent.node
    return is_boolean_operation(parent) and type_of(parent.operator) == operator


ARGUMENTS = 2
BUILTINS = ('bool', 'bytes', 'dict', 'float', 'int', 'list', 'set', 'str', 'tuple')


def report():
    return "Merge 'isinstance()' calls"


def include():
    return ['BooleanOperation']


def _is_named(node):
    return type_of(node) in ('Attribute', 'Name') and is_simple(node)


def _is_class(node):
    """A name as 'TYPES' can be a tuple, that has no '|'."""
    if not _is_named(node):
        return False
    name = extract(node)
    last = name.rpartition('.')[2]
    return name in BUILTINS or (last[0].isupper() and not last.isupper())


def _is_check(node):
    if not is_call(node) or not is_name(node.func) or node.func.value != 'isinstance':
        return False
    if len(node.args) != ARGUMENTS:
        return False
    return _is_named(node.args[0].value) and _is_class(node.args[1].value)


def filter(path):
    if not is_or(path.node.operator) or _is_inner(path, 'Or'):
        return False
    parts = _parts(path.node, 'Or')
    if not all(_is_check(part) for part in parts):
        return False
    return len({extract(part.args[0].value) for part in parts}) == 1


def fix(path):
    parts = _parts(path.node, 'Or')
    kinds = [part.args[1].value for part in parts]
    variables = {'__a': parts[0].args[0].value, **{f'__k{i}': kind for i, kind in enumerate(kinds)}}
    union = ' | '.join(f'__k{i}' for i in range(len(kinds)))
    replace_with(path, template(f'isinstance(__a, {union})', variables))
