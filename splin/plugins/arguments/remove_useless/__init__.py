from splin.operator import references
from splin.operator import traverse as walk
from splin.types import is_name, type_of


def report(path):
    return f"Remove useless arguments of '{path.node.func.value}'"


def include():
    return ['Call']


def _is_variable(use):
    """Is it not 'x.name' or 'f(name=1)'?"""
    kind = type_of(use.parent.node)
    if kind == 'Attribute':
        return use.parent.node.attr != use.node
    return kind != 'Arg' or use.parent.node.keyword != use.node


def _function(path):
    """The only function of the module with the name of the call."""
    root = path
    while type_of(root.node) != 'Module':
        root = root.parent
    name = path.node.func.value
    functions = [
        statement
        for statement in root.node.body
        if type_of(statement) == 'FunctionDef' and statement.name.value == name
    ]
    used = []
    walk(root, {'Name': lambda use: used.append(use.node.value == name and _is_variable(use))})
    is_bound_once = sum(used) == 1 + len(references(root, name))
    return functions[0] if len(functions) == 1 and is_bound_once else None


def _limit(function):
    params = function.params
    is_variadic = type_of(params.star_arg) == 'Param'
    if function.decorators or is_variadic:
        return None
    return len(params.posonly_params) + len(params.params)


def _is_droppable(arg):
    return type_of(arg.value) in ('Float', 'Integer', 'Name', 'SimpleString')


def filter(path):
    if not is_name(path.node.func):
        return False
    function = _function(path)
    limit = _limit(function) if function else None
    args = path.node.args
    if limit is None or len(args) <= limit:
        return False
    if any(arg.keyword or arg.star for arg in args):
        return False
    return all(_is_droppable(arg) for arg in args[limit:])


def fix(path):
    args = list(path.node.args)[: _limit(_function(path))]
    if args:
        args[-1].comma = None
    path.node.args = args
