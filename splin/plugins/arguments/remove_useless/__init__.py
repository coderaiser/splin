from splin.operator import createTypeChecker, references
from splin.operator import traverse as walk
from splin.types import isFunctionDef, isName, isParam, type_of


def report(path):
    return f"Remove useless arguments of '{path.node.func.value}'"


def include():
    return ['Call']


def filter(path):
    args = path.node.args
    if not args or not isName(path.node.func):
        return False
    function = _function(path)
    limit = _limit(function) if function else None
    if limit is None or len(args) <= limit:
        return False
    if any(arg.keyword or arg.star for arg in args):
        return False
    return all(_is_droppable(arg) for arg in args[limit:]) and _is_bound_once(path)


def fix(path):
    args = list(path.node.args)[: _limit(_function(path))]
    if args:
        args[-1].comma = None
    path.node.args = args


def _is_variable(use):
    """Is it not 'x.name' or 'f(name=1)'?"""
    kind = type_of(use.parent.node)
    if kind == 'Attribute':
        return use.parent.node.attr != use.node
    return kind != 'Arg' or use.parent.node.keyword != use.node


def _function(path):
    """The only function of the module with the name of the call."""
    name = path.node.func.value
    functions = [
        statement
        for statement in path.find(lambda found: not found.parent).node.body
        if isFunctionDef(statement) and statement.name.value == name
    ]
    return functions[0] if len(functions) == 1 else None


def _is_bound_once(path):
    """Is every use of the name but the 'def' itself a read?

    It walks the whole module, so ask it last.
    """
    root = path.find(lambda found: not found.parent)
    name = path.node.func.value
    used = []
    walk(root, {'Name': lambda use: used.append(use.node.value == name and _is_variable(use))})
    return sum(used) == 1 + len(references(root, name))


def _limit(function):
    params = function.params
    is_variadic = isParam(params.star_arg)
    if function.decorators or is_variadic:
        return None
    return len(params.posonly_params) + len(params.params)


_is_droppable = createTypeChecker(
    [
        '+: value -> Float',
        '+: value -> Integer',
        '+: value -> Name',
        '+: value -> SimpleString',
    ]
)
