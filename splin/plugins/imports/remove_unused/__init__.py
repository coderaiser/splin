import re

from splin.operator import is_quoted, is_referenced, remove, scope_of
from splin.operator import traverse as walk
from splin.types import is_class_def, is_name, type_of

OFF = re.compile(
    r'#\s*(pyright:.*reportUnusedImport\s*=\s*false|(ruff|flake8):\s*noqa(?!\s*:)'
    r'|(ruff|flake8):\s*noqa\s*:.*F401)'
)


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


def _comments(path):
    found = []
    walk(path, {'Comment': found.append})
    return [comment.node.value for comment in found]


def _has_noqa(statement):
    return any('noqa' in comment for comment in _comments(statement.parent))


def _is_reexport(alias):
    node = alias.node
    name, asname = node.name, node.asname
    return bool(asname) and is_name(name) and name.value == asname.name.value


def _is_guard(path):
    """An import inside of 'try' or 'with' checks that a module is there, or falls back."""
    return type_of(path.node) in ('Try', 'TryStar', 'With')


def _is_condition(path):
    """An import of one branch of 'if' stands in for what the other one defines."""
    return type_of(path.node) == 'If' and bool(path.node.orelse)


def _is_off(path):
    root = path.find(lambda found: not found.parent)
    return any(OFF.match(comment) for comment in _comments(root))


def filter(path):
    statement = path.parent
    kept = _is_future(statement) or _is_reexport(path)
    if (
        kept
        or path.find_parent(_is_guard)
        or path.find_parent(_is_condition)
        or not _is_unused(path)
    ):
        return False
    return not (_has_noqa(statement) or _is_off(path))


def _names(statement):
    return [statement.get(f'names.{index}') for index in range(len(statement.node.names))]


def fix(path):
    statement = path.parent
    if all(_is_unused(alias) for alias in _names(statement)):
        remove(statement)
    else:
        remove(path)
