import libcst as cst


class Draft:
    __slots__ = ('_node', '_table')

    def __init__(self, node, table):
        object.__setattr__(self, '_node', node)
        object.__setattr__(self, '_table', table)

    def __getattr__(self, name):
        found, value = self._table.pending(self._node, name)
        if not found:
            value = getattr(self._node, name)
        return wrap(value, self._table)

    def __eq__(self, other):
        return isinstance(other, Draft) and self._node is other._node

    def __hash__(self):
        return id(self._node)

    def __setattr__(self, name, value):
        if self._table.module is None:
            node = self._node.with_changes(**{name: unwrap(value)})
            object.__setattr__(self, '_node', node)
            return
        self._table.set_field(self._node, name, unwrap(value))


def wrap(value, table):
    if isinstance(value, cst.CSTNode):
        return Draft(value, table)
    if isinstance(value, (list, tuple)):
        return [wrap(item, table) for item in value]
    return value


def unwrap(value):
    if isinstance(value, Draft):
        return value._node
    if isinstance(value, list):
        return [unwrap(item) for item in value]
    return value
