from splin.operator import is_identical
from splin.operator import traverse as walk
from splin.types import type_of


def report():
    return 'Remove duplicate case'


def include():
    return ['If', 'Match']


def _is_pure(path):
    calls = []
    walk(path, {'Call': calls.append})
    return not calls


def _links(path):
    """The 'elif' that repeat a condition, with the branch before each."""
    seen, found = [], []
    previous, current = None, path
    while current and type_of(current.node) == 'If':
        test = current.node.test
        if any(is_identical(test, other) for other in seen):
            found.append((previous, current))
        elif _is_pure(current.get('test')):
            seen.append(test)
        previous = current
        current = current.get('orelse') if current.node.orelse else None
    return found


def _is_same(one, other):
    return not one.guard and is_identical(one.pattern, other.pattern)


def _cases(node):
    """The cases that can be reached."""
    kept = []
    for case in node.cases:
        if not any(_is_same(other, case) for other in kept):
            kept.append(case)
    return kept


def filter(path):
    if type_of(path.node) == 'Match':
        return len(_cases(path.node)) != len(path.node.cases)
    return type_of(path.parent.node) != 'If' and bool(_links(path))


def fix(path):
    if type_of(path.node) == 'Match':
        path.node.cases = _cases(path.node)
        return
    for previous, duplicate in reversed(_links(path)):
        previous.node.orelse = duplicate.node.orelse
