from splin import template
from splin.operator import replace_with
from splin.types import isFunctionDef, type_of

LOOPS = ('For', 'While')


def report():
    return "Use 'return' instead of 'break' outside of a loop"


def include():
    return ['Break']


def filter(path):
    stop = path.find(lambda found: type_of(found.node) in (*LOOPS, 'FunctionDef', 'ClassDef'))
    return bool(stop) and isFunctionDef(stop.node)


def fix(path):
    replace_with(path, template('return', statement=True).body[0])
