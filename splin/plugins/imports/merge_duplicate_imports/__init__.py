from splin.operator import remove
from splin.operator import traverse as walk
from splin.types import (
    is_attribute,
    is_import_from,
    is_import_star,
    is_simple_statement_line,
    type_of,
)


def _module_of(node):
    name = node.module
    parts = []
    while name and is_attribute(name):
        parts.insert(0, name.attr.value)
        name = name.value
    if name:
        parts.insert(0, name.value)
    return '.' * len(node.relative) + '.'.join(parts)


def report(path):
    return f"Merge duplicate imports of '{_module_of(path.node.body[0])}'"


def _comments(line):
    found = []
    walk(line, {'Comment': found.append})
    return found


def _is_aliased(node):
    """isort keeps 'as' imports apart, so they are not merged with plain ones."""
    return any(alias.asname for alias in node.names)


def _is_mergeable(line):
    if not is_simple_statement_line(line.node) or len(line.node.body) != 1:
        return False
    node = line.node.body[0]
    if not is_import_from(node) or is_import_star(node.names):
        return False
    return not (node.lpar or _is_aliased(node) or _comments(line))


def _is_import(statement):
    return is_simple_statement_line(statement) and all(
        type_of(small) in ('Import', 'ImportFrom') for small in statement.body
    )


def _is_same(one, other):
    return _module_of(one) == _module_of(other)


def _first(line):
    """The first import of the same module in the run of imports before this one."""
    block = line.parent
    statements = block.node.body
    index = statements.index(line.node)
    found = None
    for before in range(index - 1, -1, -1):
        if not _is_import(statements[before]):
            break
        other = block.get(f'body.{before}')
        if _is_mergeable(other) and _is_same(other.node.body[0], line.node.body[0]):
            found = other
    return found


def include():
    return ['SimpleStatementLine']


def filter(path):
    return _is_mergeable(path) and _first(path) is not None


def _key(alias):
    return alias.name.value


def fix(path):
    target = _first(path).node.body[0]
    names = list(target.names)
    seen = {_key(alias) for alias in names}
    names += [alias for alias in path.node.body[0].names if _key(alias) not in seen]
    target.names = names
    remove(path)
