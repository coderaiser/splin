from splin.operator import add_args, compare, uses_unbound
from splin.operator import traverse as _traverse
from splin.plugins.splin._to_function import is_top_level
from splin.types import is_lambda, is_name

INCLUDE = ['lambda: __a', 'def __name():\n    __body', 'async def __name():\n    __body']
EXCLUDE = [
    'lambda *__a: __b',
    'def __name(*__a):\n    __body',
    'async def __name(*__a):\n    __body',
]


def report():
    return "Add 'path' argument to 'traverse' visitors"


def _has_no_params(node):
    return any(compare(node, template) for template in INCLUDE) and not any(
        compare(node, template) for template in EXCLUDE
    )


def _check(push):
    def visit(path):
        if not (is_top_level(path) and path.node.name.value == 'traverse'):
            return
        visitors = []
        names = set()

        def collect(value):
            if is_lambda(value.node):
                visitors.append(value)
            if is_name(value.node):
                names.add(value.node.value)

        def visit_function(function):
            if not is_top_level(function) and function.node.name.value in names:
                visitors.append(function)

        _traverse(
            path,
            {
                'DictElement': lambda element: collect(element.get('value')),
                'dict.fromkeys(__a, __b)': lambda call: collect(call.get('args.1.value')),
            },
        )
        _traverse(path, {'FunctionDef': visit_function})
        for visitor in visitors:
            if _has_no_params(visitor.node) and uses_unbound(visitor, 'path'):
                push(visitor)

    return visit


def traverse(*, push):
    return {'FunctionDef': _check(push)}


def fix(path):
    add_args(path, ['path'])
