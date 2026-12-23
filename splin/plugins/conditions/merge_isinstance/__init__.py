from splin import template
from splin.operator import createTypeChecker, extract, is_simple, replace_with
from splin.types import isBooleanOperation, type_of

ARGUMENTS = 2
BUILTINS = ('bool', 'bytes', 'dict', 'float', 'int', 'list', 'set', 'str', 'tuple')


def report():
    return "Merge 'isinstance()' calls"


def include():
    return ['BooleanOperation']


def fix(path):
    parts = _parts(path.node, 'Or')
    kinds = [part.args[1].value for part in parts]
    variables = {'__a': parts[0].args[0].value, **{f'__k{i}': kind for i, kind in enumerate(kinds)}}
    union = ' | '.join(f'__k{i}' for i in range(len(kinds)))
    replace_with(path, template(f'isinstance(__a, {union})', variables))


def _parts(node, operator):
    """'a', 'b' and 'c' of 'a or b or c'."""
    if isBooleanOperation(node) and type_of(node.operator) == operator:
        return [*_parts(node.left, operator), *_parts(node.right, operator)]
    return [node]


def _is_inner(path, operator):
    parent = path.parent.node
    return isBooleanOperation(parent) and type_of(parent.operator) == operator


_is_named = createTypeChecker(
    [
        ('+: -> Name',),
        ('-: -> !Attribute',),
        ('+', is_simple),
    ]
)


def _is_class(node):
    """A name as 'TYPES' can be a tuple, that has no '|'."""
    if not _is_named(node):
        return False
    name = extract(node)
    last = name.rpartition('.')[2]
    return name in BUILTINS or (last[0].isupper() and not last.isupper())


_is_check = createTypeChecker(
    [
        ('-: -> !Call',),
        ('-: func -> !Name',),
        ('-: func.value', '!=', 'isinstance'),
        ('-: args.length', '!=', ARGUMENTS),
        ('-: args.0.value -> !', _is_named),
        ('+: args.1.value', _is_class),
    ]
)


def _is_inner_or(path):
    return _is_inner(path, 'Or')


def _checks_types(node):
    return all(_is_check(part) for part in _parts(node, 'Or'))


def _has_one_value(node):
    return len({extract(part.args[0].value) for part in _parts(node, 'Or')}) == 1


filter = createTypeChecker(
    [
        ('-: node.operator -> !Or',),
        ('-', _is_inner_or),
        ('-: node -> !', _checks_types),
        ('+: node', _has_one_value),
    ]
)
