import libcst as cst
import libcst.metadata as meta

REMOVE = object()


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

    def remove(self, node):
        if id(node) in self.changes:
            return False
        self.changes[id(node)] = REMOVE
        return True

    def position(self, node):
        if self._positions is None:
            wrapper = meta.MetadataWrapper(self.module, unsafe_skip_copy=True)
            self._positions = wrapper.resolve(meta.PositionProvider)
        start = self._positions[node].start
        return start.line, start.column


def _keep_lines(change, updated_node):
    lines = getattr(updated_node, 'leading_lines', None)
    if lines and hasattr(change, 'leading_lines') and not change.leading_lines:
        return change.with_changes(leading_lines=lines)
    return change


class Apply(cst.CSTTransformer):
    def __init__(self, changes):
        super().__init__()
        self.changes = changes
        self.updated = {}

    def _resolve(self, value):
        if isinstance(value, list):
            return [self._resolve(item) for item in value]
        return self.updated.get(id(value), value)

    def on_leave(self, original_node, updated_node):
        change = self.changes.get(id(original_node))
        if change is REMOVE:
            return cst.RemoveFromParent()
        result = updated_node
        if isinstance(change, dict):
            fields = {name: self._resolve(value) for name, value in change.items()}
            result = updated_node.with_changes(**fields)
        elif change is not None:
            result = _keep_lines(change, updated_node)
        self.updated[id(original_node)] = result
        return result
