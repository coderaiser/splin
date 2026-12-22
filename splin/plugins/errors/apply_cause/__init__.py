from splin import template
from splin.operator import scope_of
from splin.operator import traverse as walk
from splin.types import type_of

NAME = 'error'
OWNERS = ('ClassDef', 'ExceptHandler', 'ExceptStarHandler', 'FunctionDef', 'Lambda')


def report():
    return "Use 'from' to keep the cause of the error"


def include():
    return ['ExceptHandler']


def _is_own(path, handler):
    path = path.parent
    while type_of(path.node) not in OWNERS:
        path = path.parent
    return path.node == handler


def _raises(path):
    """The new errors of the handler itself."""
    found = []

    def visit(use):
        if (
            use.node.exc
            and type_of(use.node.exc) == 'Call'
            and not use.node.cause
            and _is_own(use, path.node)
        ):
            found.append(use.node)

    walk(path, {'Raise': visit})
    return found


def _is_free(path):
    found = []
    walk(scope_of(path), {'Name': lambda use: found.append(use.node.value == NAME)})
    return not any(found)


def filter(path):
    node = path.node
    if not node.type or not _raises(path):
        return False
    return bool(node.name) or _is_free(path)


def fix(path):
    node = path.node
    if not node.name:
        text = f'try:\n    pass\nexcept E as {NAME}:\n    pass\n'
        node.name = template(text, statement=True).handlers[0].name
    name = node.name.name.value
    cause = template(f'raise a from {name}', statement=True).body[0].cause
    for statement in _raises(path):
        statement.cause = cause
