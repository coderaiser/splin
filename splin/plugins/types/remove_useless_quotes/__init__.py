from splin import template
from splin.operator import replace_with, syntax_error
from splin.types import type_of


def report():
    return 'Remove useless quotes of the annotation'


def include():
    return ['Annotation']


def filter(path):
    node = path.node.annotation
    if type_of(node) != 'SimpleString' or node.prefix:
        return False
    text = node.raw_value
    return '\\' not in text and not syntax_error(f'x: {text}')


def fix(path):
    replace_with(path.get('annotation'), template(path.node.annotation.raw_value))
