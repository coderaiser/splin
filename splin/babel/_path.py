import dataclasses

import libcst as cst

from splin.babel._draft import Draft, unwrap


class Scope:
    def __init__(self, path):
        self.path = path

    def get_program_parent(self):
        return Scope(self.path.find(lambda found: not found.parent))


class NodePath:
    def __init__(self, node, parent=None):
        self.node = node
        self.parent = parent

    @property
    def scope(self):
        return Scope(self)

    @property
    def position(self):
        line, column = self.node._table.position(unwrap(self.node))
        return {'line': line, 'column': column}

    def get(self, dotted):
        value = self.node
        for part in dotted.split('.'):
            value = value[int(part)] if part.isdigit() else getattr(value, part)
        return NodePath(value, self)

    def find(self, predicate):
        path = self
        while path and not predicate(path):
            path = path.parent
        return path

    def find_parent(self, predicate):
        return self.parent.find(predicate) if self.parent else None

    def get_prev_sibling(self):
        return self._sibling(-1)

    def get_next_sibling(self):
        return self._sibling(1)

    def _sibling(self, step):
        holder = self.parent
        for name in _fields(holder):
            items = getattr(holder.node, name)
            if isinstance(items, list) and self.node in items:
                index = items.index(self.node) + step
                if 0 <= index < len(items):
                    return NodePath(items[index], holder)
        return None

    def replace_with(self, new_node):
        return self.node._table.replace(unwrap(self.node), unwrap(new_node))

    def remove(self):
        return self.node._table.remove(unwrap(self.node))


def _fields(path):
    if not path:
        return []
    return [field.name for field in dataclasses.fields(unwrap(path.node))]


class _Walker(cst.CSTVisitor):
    def __init__(self, table, visitors, exits):
        self.table = table
        self.visitors = visitors
        self.exits = exits
        self.nodes = []
        self.paths = []

    def on_visit(self, node):
        self.nodes.append(node)
        self.paths.append(None)
        visitor = self.visitors.get(type(node).__name__)
        if visitor:
            visitor(self._path())
        return True

    def on_leave(self, node):
        visitor = self.exits.get(type(node).__name__)
        if visitor:
            visitor(self._path())
        self.nodes.pop()
        self.paths.pop()

    def _path(self):
        last = len(self.nodes) - 1
        first = last
        while first >= 0 and self.paths[first] is None:
            first -= 1
        for index in range(first + 1, last + 1):
            parent = self.paths[index - 1] if index else None
            self.paths[index] = NodePath(Draft(self.nodes[index], self.table), parent)
        return self.paths[last]


def walk(table, root, visitors, exits):
    unwrap(root).visit(_Walker(table, visitors, exits))
