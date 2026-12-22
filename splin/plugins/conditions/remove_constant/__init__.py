from splin import template
from splin.operator import scope_of
from splin.operator import traverse as walk
from splin.types import is_function_def, is_indented_block, is_name, type_of


def _splice(path, body):
    """Put 'body' in the place of the statement."""
    node = path.node
    statements = path.parent.node.body
    index = next(i for i, statement in enumerate(statements) if statement == node)
    if body:
        is_top = not index and type_of(path.parent.node) == 'Module'
        body[0].leading_lines = [] if is_top else node.leading_lines
    new = [*statements[:index], *body, *statements[index + 1 :]]
    path.parent.node.body = new or [template('pass', statement=True)]


KEPT = ('Global', 'Nonlocal', 'Yield')
BINDINGS = (
    'AnnAssign',
    'AsName',
    'AssignTarget',
    'AugAssign',
    'ClassDef',
    'For',
    'FunctionDef',
    'Import',
    'ImportFrom',
    'NamedExpr',
)


def report():
    return 'Remove constant condition'


def include():
    return ['If']


def _constant(node):
    return node.value if is_name(node) and node.value in ('True', 'False') else None


def _split(path):
    """The names of the branch that stays and of the branch that goes."""
    other = path.node.orelse
    if _constant(path.node.test) == 'True':
        return 'body', 'orelse.body' if other else None
    return 'orelse.body' if other else None, 'body'


def filter(path):
    node = path.node
    if not _constant(node.test) or type_of(path.parent.node) == 'If':
        return False
    if node.orelse and type_of(node.orelse) != 'Else':
        return False
    kept, gone = _split(path)
    if not all(is_indented_block(path.get(name).node) for name in (kept, gone) if name):
        return False
    if not gone:
        return True
    kinds = KEPT + BINDINGS if is_function_def(scope_of(path).node) else KEPT
    found = []
    walk(path.get(gone), dict.fromkeys(kinds, found.append))
    return not found


def fix(path):
    kept, _ = _split(path)
    _splice(path, list(path.get(kept).node.body) if kept else [])
