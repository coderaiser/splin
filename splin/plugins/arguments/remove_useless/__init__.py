from splin.operator import traverse as walk
from splin.types import is_name, type_of


def report(path):
    return f"Remove useless arguments of '{path.node.func.value}'"


def include():
    return ['Call']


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
    bound = []

    def visit(found):
        target = getattr(found.node, 'target', None) or found.node.name
        bound.append(is_name(target) and target.value == name)

    walk(root, dict.fromkeys(('AssignTarget', 'ClassDef', 'FunctionDef', 'Param'), visit))
    return functions[0] if len(functions) == 1 and sum(bound) == 1 else None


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
