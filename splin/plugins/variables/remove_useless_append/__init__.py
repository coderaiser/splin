from splin.operator import createTypeChecker, is_referenced, references, remove, scope_of
from splin.operator import traverse as walk
from splin.types import isAttribute, isCall, isFunctionDef, isList, isName, type_of

DYNAMIC = ('locals', 'vars', 'eval', 'exec')
PLAIN = ('Integer', 'Float', 'SimpleString')


def report(path):
    return f"Nothing reads '{path.node.func.value.value}', remove 'append()'"


def include():
    return ['Call']


def filter(path):
    name = _list_of(path.node)
    if not name or not _is_statement(path):
        return False
    if any(type_of(arg.value) not in PLAIN for arg in path.node.args):
        return False
    scope = scope_of(path)
    if not isFunctionDef(scope.node) or any(is_referenced(scope, item) for item in DYNAMIC):
        return False
    return _is_local_list(scope, name) and _is_only_appended(scope, name)


def fix(path):
    remove(path.parent)


def _list_of(node):
    func = node.func
    if not isAttribute(func) or func.attr.value != 'append' or not isName(func.value):
        return None
    return func.value.value


_is_statement = createTypeChecker(
    [
        '+: parent.node -> Expr',
    ]
)


def _is_local_list(scope, name):
    found = []

    def assign(use):
        targets = [target.target for target in use.node.targets]
        if any(isName(target) and target.value == name for target in targets):
            found.append(isList(use.node.value))

    walk(scope, {'Assign': assign})
    return found == [True]


def _is_only_appended(scope, name):
    used = references(scope, name)
    return all(
        isAttribute(use.parent.node)
        and use.parent.node.attr.value == 'append'
        and isCall(use.parent.parent.node)
        and _is_statement(use.parent.parent)
        for use in used
    )
