from splin import template
from splin.operator import createTypeChecker, scope_of
from splin.operator import traverse as walk
from splin.types import isCall

NAME = 'error'


def report():
    return "Use 'from' to keep the cause of the error"


def include():
    return ['ExceptHandler']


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


_is_owner = createTypeChecker(
    [
        '+: node -> ClassDef',
        '+: node -> ExceptHandler',
        '+: node -> ExceptStarHandler',
        '+: node -> FunctionDef',
    ]
)


def _raises(path):
    """The new errors of the handler itself."""
    found = []

    def visit(use):
        if (
            use.node.exc
            and isCall(use.node.exc)
            and not use.node.cause
            and use.find_parent(_is_owner).node == path.node
        ):
            found.append(use.node)

    walk(path, {'Raise': visit})
    return found


def _is_free(path):
    found = []
    walk(scope_of(path), {'Name': lambda use: found.append(use.node.value == NAME)})
    return not any(found)
