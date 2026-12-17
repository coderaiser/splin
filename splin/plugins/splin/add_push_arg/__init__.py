from splin.operator import add_args
from splin.operator import traverse as _traverse
from splin.plugins.splin._to_function import is_top_level


def report():
    return "Add 'push' argument to 'traverse'"


def _declares(function, name):
    params = function.params
    return any(param.name.value == name for param in [*params.params, *params.kwonly_params])


def _uses(path, name):
    names = []
    _traverse(path, {'Name': lambda found: names.append(found.node.value)})
    return name in names


def traverse(*, push):
    def visit(path):
        function = path.node
        is_traverse = is_top_level(path) and function.name.value == 'traverse'
        if is_traverse and not _declares(function, 'push') and _uses(path.get('body'), 'push'):
            push(path)

    return {'FunctionDef': visit}


def fix(path):
    add_args(path, ['push'], keyword_only=True)
