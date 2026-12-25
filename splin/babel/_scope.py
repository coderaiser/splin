import keyword

import libcst as cst
import libcst.metadata as meta

from splin.babel._draft import unwrap
from splin.babel._path import Scope, walk

_WITH_BODY = (cst.FunctionDef, cst.ClassDef, cst.Lambda)


_DECLARATIONS = (
    cst.Assign,
    cst.AnnAssign,
    cst.AugAssign,
    cst.NamedExpr,
    cst.FunctionDef,
    cst.ClassDef,
    cst.Param,
    cst.For,
    cst.CompFor,
    cst.WithItem,
    cst.ExceptHandler,
    cst.ImportAlias,
    cst.Import,
    cst.ImportFrom,
)
_KINDS = {
    'Param': 'param',
    'FunctionDef': 'hoisted',
    'ClassDef': 'let',
    'Import': 'module',
    'ImportFrom': 'module',
    'ImportAlias': 'module',
}


class Binding:
    def __init__(self, identifier, declarations, reference_paths):
        self.identifier = identifier
        self.path, *self.constant_violations = declarations
        self.kind = _KINDS.get(type(unwrap(self.path.node)).__name__, 'var')
        self.reference_paths = reference_paths
        self.references = len(reference_paths)
        self.referenced = bool(reference_paths)
        self.constant = not self.constant_violations


def _declaration(path):
    while not isinstance(unwrap(path.node), _DECLARATIONS):
        path = path.parent
    return path


def _name_of(assignment):
    node = assignment.node
    if isinstance(node, cst.Name):
        return node
    if isinstance(node, cst.FunctionDef | cst.ClassDef | cst.Param):
        return node.name
    for alias in node.names:
        if alias.asname and alias.asname.name.value == assignment.name:
            return alias.asname.name
    return None


class _Everything:
    def __init__(self, paths):
        self.paths = paths

    def get(self, _type):
        return self._record

    def _record(self, path):
        self.paths[id(unwrap(path.node))] = path


class _Lookup:
    def __init__(self, path, name):
        table = path.node._table
        self.table = table
        self.name = name
        self.assignments = []
        if table.module is None:
            return
        self.scopes = table.resolve(meta.ScopeProvider)
        node = unwrap(path.node)
        inner = node.body if isinstance(node, _WITH_BODY) else node
        scope = self.scopes.get(inner)
        if scope is None:
            return
        found = [item for item in scope[name] if isinstance(item, meta.Assignment)]
        self.assignments = sorted(found, key=lambda item: table.position(item.node))
        if 'paths' not in table.cache:
            table.cache['paths'] = {}
            walk(table, table.module, _Everything(table.cache['paths']), {})
        self.paths = table.cache['paths']

    def references(self):
        nodes = {
            id(access.node): access.node for item in self.assignments for access in item.references
        }
        return sorted(nodes.values(), key=self.table.position)

    def is_exported(self):
        if not any(isinstance(item.scope, meta.GlobalScope) for item in self.assignments):
            return False
        return any(self.name in _strings(value) for value in self._all_values())

    def _all_values(self):
        for item in self.scopes[self.table.module]['__all__']:
            yield self.paths[id(item.node)].parent.parent.node._node.value

    def statements(self):
        owners = {item.scope for item in self.assignments}
        for path in self.paths.values():
            node = unwrap(path.node)
            if not isinstance(node, cst.Global | cst.Nonlocal):
                continue
            names = [item.name for item in node.names if item.name.value == self.name]
            if names and owners & {item.scope for item in self.scopes[node][self.name]}:
                yield from names


def _strings(node):
    return [
        child.evaluated_value for child in _descendants(node) if isinstance(child, cst.SimpleString)
    ]


def _descendants(node):
    found = []
    node.visit(_Collect(found))
    return found


class _Collect(cst.CSTVisitor):
    def __init__(self, found):
        self.found = found

    def on_visit(self, node):
        self.found.append(node)
        return True


def _is_augmented(path):
    parent = unwrap(path.parent.node)
    return isinstance(parent, cst.AugAssign) and parent.target is unwrap(path.node)


def _parse_name(node):
    if isinstance(node, str):
        return node
    node = unwrap(node)
    if isinstance(node, cst.Name):
        return node.value
    if isinstance(node, cst.Attribute):
        return _parse_name(node.value)
    return ''


def get_binding(path, node):
    name = _parse_name(node)
    lookup = _Lookup(path, name)
    if not lookup.assignments:
        return None
    paths = lookup.paths
    declarations = [paths[id(_name_of(item) or item.node)] for item in lookup.assignments]
    used = [paths[id(node)] for node in lookup.references()]
    changed = [*declarations, *(found for found in used if _is_augmented(found))]
    changed.sort(key=lambda found: lookup.table.position(unwrap(found.node)))
    return Binding(
        changed[0].node,
        [_declaration(found) for found in changed],
        [found for found in used if not _is_augmented(found)],
    )


def get_binding_path(path, node):
    binding = get_binding(path, node)
    return binding and binding.path


def _is_new_name(lookup, name):
    if not name.isidentifier() or keyword.iskeyword(name) or name in lookup.table.renamed:
        return False
    nodes = (unwrap(path.node) for path in lookup.paths.values())
    return not any(isinstance(node, cst.Name) and node.value == name for node in nodes)


def rename(path, old, new):
    lookup = _Lookup(path, old)
    table = lookup.table
    if not lookup.assignments or not _is_new_name(lookup, new):
        return False
    declarations = [_name_of(item) for item in lookup.assignments]
    references = lookup.references()
    in_class = any(isinstance(item.scope, meta.ClassScope) for item in lookup.assignments)
    is_plain = all(isinstance(node, cst.Name) for node in [*declarations, *references])
    if in_class or not is_plain or lookup.is_exported():
        return False
    for node in [*declarations, *references, *lookup.statements()]:
        table.set_field(node, 'value', new)
    table.renamed.add(new)
    return True


def _rename_in_scope(scope, old, new):
    return rename(scope.path, old, new)


Scope.rename = _rename_in_scope
