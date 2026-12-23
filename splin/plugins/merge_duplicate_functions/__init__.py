import sys

from splin import template
from splin.operator import createTypeChecker, is_identical, is_referenced, replace_with
from splin.types import isModule

name = 'merge-duplicate-functions'


def report(path):
    return f"Merge duplicate function '{path.node.name.value}'"


def include():
    return ['FunctionDef']


def filter(path):
    is_top = isModule(path.parent.node)
    return is_top and isCandidate(path) and _original(path) is not None


def fix(path):
    text = f'{path.node.name.value} = {_original(path)}'
    replace_with(path, template(text, statement=True))


def _is_same(one, other):
    if bool(one.asynchronous) != bool(other.asynchronous):
        return False
    pairs = [(one.params, other.params), (one.body, other.body), (one.returns, other.returns)]
    return all(is_identical(first, second) for first, second in pairs)


def _original(path):
    module = path.parent
    index = module.node.body.index(path.node)
    for before in range(index):
        other = module.get(f'body.{before}')
        if isCandidate(other) and _is_same(other.node, path.node):
            return other.node.name.value
    return None


isOneLine = createTypeChecker(
    [
        ('-: length', '!=', 1),
        ('+: 0 -> SimpleStatementLine',),
    ]
)


def isUnused(path):
    return not is_referenced(path, path.node.name.value)


isCandidate = createTypeChecker(
    [
        ('-: node -> !FunctionDef',),
        ('-: node.decorators -> +',),
        ('-: node.body -> !IndentedBlock',),
        ('-: node.body.body', isOneLine),
        ('+', isUnused),
    ]
)


rules = {
    'merge-duplicate-functions': sys.modules[__name__],
}
