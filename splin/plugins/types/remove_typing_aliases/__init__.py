from splin import template
from splin.operator import get_binding, insert_after, is_quoted, references, remove, replace_with
from splin.types import isImportStar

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


def report(path):
    names = ', '.join(alias.name.value for alias in _aliases(path))
    return f"Use modern types instead of aliases of 'typing': {names}"


def include():
    return ['ImportFrom']


def filter(path):
    return bool(_aliases(path))


def fix(path):
    old = _aliases(path)
    names = [alias.name.value for alias in old]
    kept = [alias for alias in path.node.names if alias not in old]
    _replace_builtins(path, names)
    imported = _import_abc(names)
    line = path.parent
    if kept:
        _keep(path, kept)
        if imported is not None:
            insert_after(line, imported)
    elif imported is not None:
        replace_with(line, imported)
    else:
        remove(line)


def _replace_builtins(path, names):
    root = path.find(lambda found: not found.parent)
    for name in names:
        if name in BUILTINS:
            for use in references(root, name):
                replace_with(use, template(BUILTINS[name]))


def _import_abc(names):
    moved = ', '.join(name for name in names if name in ABC)
    if not moved:
        return None
    return template(f'from collections.abc import {moved}', statement=True)


def _keep(path, kept):
    last = template('from a import b', statement=True).body[0].names[0]
    kept[-1].comma = last.comma
    path.node.names = kept


def _is_old(root, alias):
    name = alias.name.value
    if alias.asname or name not in (*BUILTINS, *ABC):
        return False
    if is_quoted(root, name) or get_binding(root, name).constant_violations:
        return False
    return name in ABC or not get_binding(root, BUILTINS[name])


def _aliases(path):
    node = path.node
    if getattr(node.module, 'value', None) != 'typing' or isImportStar(node.names):
        return []
    root = path.find(lambda found: not found.parent)
    return [alias for alias in node.names if _is_old(root, alias)]
