from splin.operator import replace_with_multiple, scope_of
from splin.operator import traverse as walk
from splin.types import isElse, isFunctionDef, isIf, isIndentedBlock, isName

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


def filter(path):
    node = path.node
    if not _constant(node.test) or isIf(path.parent.node):
        return False
    if node.orelse and not isElse(node.orelse):
        return False
    kept, gone = _split(path)
    if not all(isIndentedBlock(path.get(name).node) for name in (kept, gone) if name):
        return False
    if not gone:
        return True
    kinds = KEPT + BINDINGS if isFunctionDef(scope_of(path).node) else KEPT
    found = []
    walk(path.get(gone), dict.fromkeys(kinds, found.append))
    return not found


def fix(path):
    kept, _ = _split(path)
    body = list(path.get(kept).node.body) if kept else []
    replace_with_multiple(path, body)


def _constant(node):
    return node.value if isName(node) and node.value in ('True', 'False') else None


def _split(path):
    """The names of the branch that stays and of the branch that goes."""
    other = path.node.orelse
    if _constant(path.node.test) == 'True':
        return 'body', 'orelse.body' if other else None
    return 'orelse.body' if other else None, 'body'
