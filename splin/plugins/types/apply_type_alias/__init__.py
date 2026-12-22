from splin import template
from splin.operator import replace_with
from splin.operator import traverse as walk
from splin.types import is_name, is_simple_statement_line


def report():
    return "Use 'type' statement instead of 'TypeAlias'"


def include():
    return ['AnnAssign']


def _count(path, name):
    found = []
    walk(path, {'Name': lambda use: found.append(use.node.value == name)})
    return sum(found)


def filter(path):
    """An alias of 'type' can not be used as a value, as in 'isinstance()'."""
    node = path.node
    annotation = node.annotation.annotation
    if not is_name(annotation) or annotation.value != 'TypeAlias':
        return False
    line = path.parent.node
    if not node.value or not is_name(node.target) or not is_simple_statement_line(line):
        return False
    root = path
    while root.parent:
        root = root.parent
    annotated = []
    name = node.target.value
    walk(root, {'Annotation': lambda use: annotated.append(_count(use, name))})
    return _count(root, name) == sum(annotated) + 1


def fix(path):
    node = path.node
    variables = {'__a': node.target, '__b': node.value}
    statement = template('type __a = __b', variables, statement=True)
    statement.leading_lines = path.parent.node.leading_lines
    replace_with(path.parent, statement)
