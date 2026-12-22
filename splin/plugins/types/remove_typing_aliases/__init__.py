from splin import template
from splin.operator import get_binding, insert_after, is_quoted, references, remove, replace_with
from splin.types import type_of

BUILTINS = {
    'Dict': 'dict',
    'FrozenSet': 'frozenset',
    'List': 'list',
    'Set': 'set',
    'Tuple': 'tuple',
    'Type': 'type',
}
ABC = (
    'AsyncGenerator',
    'AsyncIterable',
    'AsyncIterator',
    'Awaitable',
    'Callable',
    'Collection',
    'Container',
    'Coroutine',
    'Generator',
    'Hashable',
    'Iterable',
    'Iterator',
    'Mapping',
    'MutableMapping',
    'MutableSequence',
    'MutableSet',
    'Sequence',
)


def include():
    return ['ImportFrom']


def _root(path):
    while path.parent:
        path = path.parent
    return path


def _is_old(root, alias):
    name = alias.name.value
    if alias.asname or name not in (*BUILTINS, *ABC):
        return False
    if is_quoted(root, name) or get_binding(root, name).constant_violations:
        return False
    return name in ABC or not get_binding(root, BUILTINS[name])


def _aliases(path):
    node = path.node
    if getattr(node.module, 'value', None) != 'typing' or type_of(node.names) == 'ImportStar':
        return []
    root = _root(path)
    return [alias for alias in node.names if _is_old(root, alias)]


def filter(path):
    return bool(_aliases(path))


def report(path):
    names = ', '.join(alias.name.value for alias in _aliases(path))
    return f"Use modern types instead of aliases of 'typing': {names}"


def fix(path):
    old = _aliases(path)
    root = _root(path)
    names = [alias.name.value for alias in old]
    for name in names:
        if name in BUILTINS:
            for use in references(root, name):
                replace_with(use, template(BUILTINS[name]))
    moved = ', '.join(name for name in names if name in ABC)
    kept = [alias for alias in path.node.names if alias not in old]
    line = path.parent
    if moved:
        statement = template(f'from collections.abc import {moved}', statement=True)
    if kept:
        kept[-1].comma = template('from a import b', statement=True).body[0].names[0].comma
        path.node.names = kept
        if moved:
            insert_after(line, statement)
    elif moved:
        replace_with(line, statement)
    else:
        remove(line)
