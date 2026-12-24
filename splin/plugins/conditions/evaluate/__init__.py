from splin.operator import createTypeChecker, get_binding, replace_with_multiple, scope_of
from splin.types import isElse, isFunctionDef, isIf, isName


def report(path):
    return f"'{path.node.test.value}' is a constant, remove the condition"


def include():
    return ['If']


def filter(path):
    orelse = path.node.orelse
    is_plain = not isIf(path.parent.node) and (not orelse or isElse(orelse))
    return is_plain and hasBlocks(path) and _constant(path) is not None


def fix(path):
    node = path.node
    if _constant(path) == 'True':
        replace_with_multiple(path, list(node.body.body))
        return
    replace_with_multiple(path, list(node.orelse.body.body) if node.orelse else [])


def _constant(path):
    test = path.node.test
    if not isName(test) or not isFunctionDef(scope_of(path).node):
        return None
    binding = get_binding(path, test.value)
    if not binding or binding.kind != 'var' or not binding.constant:
        return None
    if scope_of(binding.path).node != scope_of(path).node:
        return None
    value = getattr(binding.path.node, 'value', None)
    if value is None or not isName(value) or value.value not in ('True', 'False'):
        return None
    return value.value


hasBlocks = createTypeChecker(
    [
        '+: node.body -> IndentedBlock',
    ]
)
