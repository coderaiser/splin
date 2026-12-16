import libcst as cst
import libcst.metadata as meta


class Table:
    def __init__(self, module):
        self.module = module
        self.changes = {}
        self._positions = None

    def pending(self, node, name):
        change = self.changes.get(id(node))
        if isinstance(change, dict) and name in change:
            return True, change[name]
        return False, None

    def set_field(self, node, name, value):
        change = self.changes.setdefault(id(node), {})
        if isinstance(change, dict):
            change[name] = value

    def replace(self, node, new_node):
        if id(node) in self.changes:
            return False
        self.changes[id(node)] = new_node
        return True

    def position(self, node):
        if self._positions is None:
            wrapper = meta.MetadataWrapper(self.module, unsafe_skip_copy=True)
            self._positions = wrapper.resolve(meta.PositionProvider)
        start = self._positions[node].start
        return start.line, start.column


class Apply(cst.CSTTransformer):
    def __init__(self, changes):
        super().__init__()
        self.changes = changes

    def on_leave(self, original_node, updated_node):
        change = self.changes.get(id(original_node))
        if change is None:
            return updated_node
        if isinstance(change, dict):
            return updated_node.with_changes(**change)
        return change
