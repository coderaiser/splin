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
    def __init__(self, table, enter):
        self.table = table
        self.enter = enter
        self.stack = []

    def on_visit(self, node):
        path = NodePath(Draft(node, self.table), self.stack[-1] if self.stack else None)
        self.stack.append(path)
        self.enter(path, node)
        return True

    def on_leave(self, _node):
        self.stack.pop()


def walk(table, root, enter):
    unwrap(root).visit(_Walker(table, enter))
