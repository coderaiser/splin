from splin.operator import add_args, uses_unbound
from splin.plugins.splin._to_function import is_top_level

NAMES = ('push', 'store', 'list_store', 'path_store', 'options')


def report():
    return "Add missing argument to 'traverse'"


def _declares(function, name):
    params = function.params
    return any(param.name.value == name for param in [*params.params, *params.kwonly_params])


def _first_missing(function, module):
    for name in NAMES:
        if not _declares(function, name) and uses_unbound(module, name):
            return name

    return None


def _is_traverse(path):
    return is_top_level(path) and path.node.name.value == 'traverse'


def traverse(*, push):
    def visit(path):
        if _is_traverse(path) and _first_missing(path.node, path.parent) is not None:
            push(path)

    return {'FunctionDef': visit}


def fix(path):
    name = _first_missing(path.node, path.parent)
    add_args(path, [name], keyword_only=True)
