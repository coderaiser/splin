import builtins
import copy
import sys

from splin.operator import references
from splin.operator import traverse as walk
from splin.types import (
    is_function_def,
    is_import_star,
    is_indented_block,
    is_name,
    is_param,
    is_simple_statement_line,
    type_of,
)

name = 'declare-before-reference'

DEFERRED = (
    'Annotation',
    'ClassDef',
    'DictComp',
    'FunctionDef',
    'GeneratorExp',
    'Import',
    'ImportFrom',
    'Lambda',
    'ListComp',
    'SetComp',
)
UNPACKING = ('Element', 'List', 'StarredElement', 'Tuple')
STORES = ('AnnAssign', 'AssignTarget', 'AugAssign', 'For', 'NamedExpr')
LITERALS = ('Float', 'Integer', 'SimpleString')
CONSTANTS = ('False', 'None', 'True')


def report(path):
    return f"Declare '{path.node.value}' before referencing it"


def _leftmost(node):
    return node if is_name(node) else _leftmost(node.value)


def _declared(statement):
    kind = type_of(statement)
    if kind in ('FunctionDef', 'ClassDef'):
        return [statement.name.value]
    if not is_simple_statement_line(statement):
        return []
    names = []
    for small in statement.body:
        small_kind = type_of(small)
        if small_kind == 'Assign':
            targets = [item.target for item in small.targets]
            names += [item.value for item in targets if is_name(item)]
        elif small_kind in ('Import', 'ImportFrom') and not is_import_star(small.names):
            for alias in small.names:
                bound = alias.asname.name if alias.asname else _leftmost(alias.name)
                names.append(bound.value)
    return names


def _is_eager(found):
    parent = found.parent
    while parent:
        if type_of(parent.node) in DEFERRED:
            return False
        parent = parent.parent
    return True


def _ignored(scope):
    names = set(dir(builtins))
    found = []
    walk(scope, {'Global': found.append, 'Nonlocal': found.append, 'Param': found.append})
    for path in found:
        if is_param(path.node):
            names.add(path.node.name.value)
        else:
            names.update(item.name.value for item in path.node.names)
    return names


def _is_stored(found):
    child, parent = found, found.parent
    while type_of(parent.node) in UNPACKING:
        child, parent = parent, parent.parent
    kind = type_of(parent.node)
    if kind == 'AsName':
        return True
    return kind in STORES and child.node == parent.node.target


def _stored(block):
    stored = {}
    for index in range(len(block.node.body)):
        found = []
        walk(block.get(f'body.{index}'), {'Name': found.append})
        for path in found:
            if _is_stored(path):
                stored.setdefault(path.node.value, index)
    return stored


def _first_read(block, stored, index, name):
    if stored.get(name, index) < index:
        return None
    for before in range(index):
        for found in references(block.get(f'body.{before}'), name):
            if _is_eager(found):
                return _attach(found, block)
    return None


def _attach(found, block):
    attached = copy.copy(found)
    attached.parent = _attach(found.parent, block) if found.parent else block
    return attached


def _check(block, scope, push):
    seen = _ignored(scope)
    stored = _stored(block)
    for index, statement in enumerate(block.node.body):
        for declared in _declared(statement):
            if declared in seen or declared.startswith('__'):
                continue
            seen.add(declared)
            found = _first_read(block, stored, index, declared)
            if found:
                push(found)


def traverse(*, push):
    def module(path):
        _check(path, path, push)

    def function(path):
        if is_indented_block(path.node.body):
            _check(path.get('body'), path, push)

    return {'Module': module, 'FunctionDef': function}


def _is_block(path):
    kind = type_of(path.node)
    if kind == 'Module':
        return True
    return kind == 'IndentedBlock' and is_function_def(path.parent.node)


def _is_safe_to_move(statement):
    kind = type_of(statement)
    if kind == 'FunctionDef':
        params = statement.params
        plain = not (statement.decorators or statement.returns)
        return plain and not any(item.default or item.annotation for item in params.params)
    if kind == 'ClassDef':
        return False
    return all(_is_plain(small) for small in statement.body)


def _is_plain(small):
    kind = type_of(small)
    if kind in ('Import', 'ImportFrom'):
        return True
    if kind != 'Assign':
        return False
    value = small.value
    if is_name(value):
        return value.value in CONSTANTS
    return type_of(value) in LITERALS


def fix(path):
    name = path.node.value
    use = path
    while not _is_block(use.parent):
        use = use.parent
    block = use.parent.node
    statements = block.body
    declaration = next(item for item in statements if name in _declared(item))
    index = statements.index(use.node)
    if statements.index(declaration) < index or not _is_safe_to_move(declaration):
        return
    lines = declaration.leading_lines
    declaration.leading_lines, use.node.leading_lines = use.node.leading_lines, lines
    rest = [item for item in statements if item != declaration]
    block.body = [*rest[:index], declaration, *rest[index:]]


rules = {
    'declare-before-reference': sys.modules[__name__],
}
