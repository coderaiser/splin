from splin.operator import add_args
from splin.operator import traverse as _traverse
from splin.plugins.splin._to_function import is_top_level
from splin.types import is_lambda

NAMES = ('match', 'replace')
ARGS = ['variables', 'path']


def report():
    return "Add 'variables' and 'path' arguments"


def _is_short(function):
    return len(function.params.params) < len(ARGS)


def _check(push):
    def visit_element(element):
        if is_lambda(element.node.value) and _is_short(element.node.value):
            push(element.get('value'))

    def visit_call(call):
        function = call.node.args[1].value
        if is_lambda(function) and _is_short(function):
            push(call.get('args.1.value'))

    def visit(path):
        if is_top_level(path) and path.node.name.value in NAMES:
            _traverse(path, {'DictElement': visit_element, 'dict.fromkeys(__args)': visit_call})

    return visit


def traverse(*, push):
    return {'FunctionDef': _check(push)}


def fix(path):
    add_args(path, ARGS)
