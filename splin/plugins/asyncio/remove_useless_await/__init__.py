from splin.operator import replace_with
from splin.types import isName, type_of

LITERALS = ('Integer', 'Float', 'SimpleString', 'List', 'Dict', 'Set')
CONSTANTS = ('True', 'False', 'None')


def report():
    return "Remove 'await' of a value that is not awaitable"


def include():
    return ['Await']


def filter(path):
    value = path.node.expression
    if isName(value):
        return value.value in CONSTANTS
    return type_of(value) in LITERALS


def fix(path):
    replace_with(path, path.node.expression)
