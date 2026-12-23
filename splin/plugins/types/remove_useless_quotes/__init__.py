from splin import template
from splin.operator import createTypeChecker, replace_with, syntax_error


def report():
    return 'Remove useless quotes of the annotation'


def include():
    return ['Annotation']


def fix(path):
    replace_with(path.get('annotation'), template(path.node.annotation.raw_value))


def _is_annotation(text):
    return '\\' not in text and not syntax_error(f'x: {text}')


filter = createTypeChecker(
    [
        ('-: node.annotation -> !SimpleString',),
        ('-: node.annotation.prefix -> +',),
        ('+: node.annotation.raw_value', _is_annotation),
    ]
)
