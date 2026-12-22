import libcst as cst

from splin.babel._draft import Draft, unwrap


class NodePath:
    def __init__(self, node, parent=None):
        self.node = node
        self.parent = parent

    @property
    def position(self):
        line, column = self.node._table.position(unwrap(self.node))
        return {'line': line, 'column': column}

    def get(self, dotted):
        value = self.node
        for part in dotted.split('.'):
            value = value[int(part)] if part.isdigit() else getattr(value, part)
        return NodePath(value, self)

    def replace_with(self, new_node):
        return self.node._table.replace(unwrap(self.node), unwrap(new_node))

    def remove(self):
        return self.node._table.remove(unwrap(self.node))


class _Walker(cst.CSTVisitor):
    def __init__(self, table, visitors):
        self.table = table
        self.visitors = visitors
        self.nodes = []
        self.paths = []

    def on_visit(self, node):
        self.nodes.append(node)
        self.paths.append(None)
        visitor = self.visitors.get(type(node).__name__)
        if visitor:
            visitor(self._path())
        return True

    def on_leave(self, _node):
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


def walk(table, root, visitors):
    unwrap(root).visit(_Walker(table, visitors))
