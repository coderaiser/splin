from splin.operator import add_args
from splin.plugins.splin._to_function import is_top_level
from splin.types import is_lambda, is_without_params

NAME = 'filter'


def report():
    return "Add 'path' argument to 'filter'"


def _is_filter(path):
    return is_top_level(path) and path.node.name.value == NAME


def traverse(*, push):
    def visit_function(path):
        if _is_filter(path) and is_without_params(path.node):
            push(path)

    def visit_statement(path):
        function = path.node.body[0].value
        if is_top_level(path) and is_lambda(function) and is_without_params(function):
            push(path.get('body.0.value'))

    return {'FunctionDef': visit_function, 'filter = __a': visit_statement}


def fix(path):
    add_args(path, ['path'])
