from splin.operator import add_args, uses_unbound
from splin.plugins.splin._to_function import is_top_level
from splin.types import is_simple_statement_line

LAMBDA = 'fix = lambda: __a'


def report():
    return "Add 'path' argument to 'fix'"


def include():
    return ['def fix():\n    __body', 'async def fix():\n    __body', LAMBDA]


def exclude():
    return [
        'def fix(*__a):\n    __body',
        'async def fix(*__a):\n    __body',
        'fix = lambda *__a: __b',
    ]


def filter(path):
    return is_top_level(path) and uses_unbound(path, 'path')


def fix(path):
    if is_simple_statement_line(path.node):
        path = path.get('body.0.value')
    add_args(path, ['path'])
