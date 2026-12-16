from splin.babel._draft import unwrap


class NodePath:
    def __init__(self, node):
        self.node = node

    @property
    def position(self):
        line, column = self.node._table.position(unwrap(self.node))
        return {"line": line, "column": column}

    def replace_with(self, new_node):
        return self.node._table.replace(unwrap(self.node), unwrap(new_node))
