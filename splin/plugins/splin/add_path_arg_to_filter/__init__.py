from splin.operator import add_args
from splin.plugins.splin._to_function import is_top_level
from splin.types import is_simple_statement_line

LAMBDA = 'filter = lambda: __a'


def report():
    return "Add 'path' argument to 'filter'"


def include():
    return ['def filter():\n    __body', 'async def filter():\n    __body', LAMBDA]


def exclude():
    return [
        'def filter(*__a):\n    __body',
        'async def filter(*__a):\n    __body',
        'filter = lambda *__a: __b',
    ]


filter = is_top_level


def fix(path):
    if is_simple_statement_line(path.node):
        path = path.get('body.0.value')
    add_args(path, ['path'])
