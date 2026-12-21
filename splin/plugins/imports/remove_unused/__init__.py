from splin.operator import is_quoted, is_referenced, remove, scope_of
from splin.types import is_class_def, is_name


def _leftmost(node):
    return node if is_name(node) else _leftmost(node.value)


def _bound(alias):
    node = alias.node
    return (node.asname.name if node.asname else _leftmost(node.name)).value


def report(path):
    return f"'{_bound(path)}' is imported but never used"


def include():
    return ['ImportAlias']


def _is_unused(alias):
    scope = scope_of(alias)
    name = _bound(alias)
    return not is_class_def(scope.node) and not (
        is_referenced(scope, name) or is_quoted(scope, name)
    )


def _is_future(statement):
    module = getattr(statement.node, 'module', None)
    return getattr(module, 'value', None) == '__future__'


def _has_noqa(statement):
    comment = statement.parent.node.trailing_whitespace.comment
    return comment is not None and 'noqa' in comment.value


def filter(path):
    statement = path.parent
    return not (_is_future(statement) or _has_noqa(statement)) and _is_unused(path)


def _names(statement):
    return [statement.get(f'names.{index}') for index in range(len(statement.node.names))]


def fix(path):
    statement = path.parent
    if all(_is_unused(alias) for alias in _names(statement)):
        remove(statement)
    else:
        remove(path)
