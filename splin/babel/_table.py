import libcst as cst
import libcst.metadata as meta

REMOVE = object()
LISTS = {
    'Call': 'args',
    'Dict': 'elements',
    'Import': 'names',
    'ImportFrom': 'names',
    'Parameters': 'params',
    'Set': 'elements',
}


class Table:
    def __init__(self, module, parsed=None):
        self.module = module
        self.parsed = parsed
        self.changes = {}
        self._resolved = parsed.resolved if parsed else {}
        self.renamed = set()
        self.reads = {}
        self.cache = {}

    def pending(self, node, name):
        change = self.changes.get(id(node))
        if isinstance(change, dict) and name in change:
            return True, change[name]
        return False, None

    def set_field(self, node, name, value):
        self.cache.clear()
        change = self.changes.setdefault(id(node), {})
        if isinstance(change, dict):
            change[name] = value
        if name == 'body' and isinstance(value, list):
            self._follow(list(node.body), value)

    def _follow(self, old, new):
        """The statements of a block could be moved to another block already."""
        for change in self.changes.values():
            body = change.get('body') if isinstance(change, dict) else None
            if not isinstance(body, list) or body is new:
                continue
            start = next((i for i, item in enumerate(body) if old and item is old[0]), None)
            if start is None:
                continue
            end = start + len(old)
            if [*map(id, body[start:end])] == [*map(id, old)]:
                change['body'] = [*body[:start], *new, *body[end:]]

    def replace(self, node, new_node):
        self.cache.clear()
        if id(node) in self.changes:
            return False
        self.changes[id(node)] = new_node
        return True

    def remove(self, node):
        self.cache.clear()
        if id(node) in self.changes:
            return False
        self.changes[id(node)] = REMOVE
        return True

    def is_removed(self, node):
        return self.changes.get(id(node)) is REMOVE

    def resolve(self, provider):
        if provider not in self._resolved:
            wrapper = meta.MetadataWrapper(self.module, unsafe_skip_copy=True)
            self._resolved[provider] = wrapper.resolve(provider)
        return self._resolved[provider]

    def position(self, node):
        start = self.resolve(meta.PositionProvider)[node].start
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

    def _removed(self, node):
        return self.changes.get(id(node)) is REMOVE

    def _tidy_body(self, original, updated):
        if not updated.body or not self._removed(original.body[0]):
            return updated
        first = updated.body[0]
        lines = list(first.leading_lines)
        while lines and lines[0].comment is None:
            lines.pop(0)
        return updated.with_changes(
            body=[first.with_changes(leading_lines=lines), *updated.body[1:]]
        )

    def on_visit(self, node):
        field = LISTS.get(type(node).__name__)
        if field:
            self._close(getattr(node, field))
        return True

    def _close(self, items):
        if isinstance(items, cst.ImportStar) or not items or not self._removed(items[-1]):
            return
        kept = [item for item in items if not self._removed(item)]
        if kept and isinstance(self.changes.get(id(kept[-1]), {}), dict):
            self.changes.setdefault(id(kept[-1]), {})['comma'] = items[-1].comma

    def _tidy(self, original, updated):
        if isinstance(original, cst.Module | cst.IndentedBlock):
            return self._tidy_body(original, updated)
        return updated

    def on_leave(self, original_node, updated_node):
        change = self.changes.get(id(original_node))
        if change is REMOVE:
            return cst.RemoveFromParent()
        result = self._tidy(original_node, updated_node)
        if isinstance(change, dict):
            fields = {name: self._resolve(value) for name, value in change.items()}
            result = result.with_changes(**fields)
        elif change is not None:
            result = _keep_lines(change, updated_node)
        self.updated[id(original_node)] = result
        return result
