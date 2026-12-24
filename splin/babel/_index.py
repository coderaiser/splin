import bisect

import libcst as cst

from splin.babel._draft import Draft
from splin.babel._path import NodePath


def get_event_prefix(event):
    return event[:3]


class _Indexer(cst.CSTVisitor):
    def __init__(self, index):
        self.index = index
        self.stack = []

    def on_visit(self, node):
        index = self.index
        position = len(index.nodes)
        index.nodes.append(node)
        index.parents.append(self.stack[-1] if self.stack else -1)
        index.ends.append(0)
        index.by_type.setdefault(type(node).__name__, []).append(position)
        index.ids.setdefault(id(node), position)
        self.stack.append(position)
        return True

    def on_leave(self, _node):
        self.index.ends[self.stack.pop()] = len(self.index.nodes)


class Index:
    """Every node of a tree in the order of the code, with the place where its subtree ends."""

    def __init__(self, module):
        self.nodes = []
        self.parents = []
        self.ends = []
        self.by_type = {}
        self.ids = {}
        module.visit(_Indexer(self))

    def positions(self, start, names):
        found = []
        for name in names:
            items = self.by_type.get(name, ())
            first = bisect.bisect_left(items, start)
            last = bisect.bisect_left(items, self.ends[start])
            found.extend(items[first:last])
        return sorted(found)

    def events(self, start, enters, exits):
        found = [(position, 1, 0, position, enters) for position in self.positions(start, enters)]
        found += [
            (self.ends[position], 0, -position, position, exits)
            for position in self.positions(start, exits)
        ]
        return [event[3:] for event in sorted(found, key=get_event_prefix)]

    def path(self, table, start, position, paths):
        chain = []
        current = position
        while current not in paths:
            chain.append(current)
            if current == start:
                break
            current = self.parents[current]
        for item in reversed(chain):
            parent = None if item == start else paths[self.parents[item]]
            paths[item] = NodePath(Draft(self.nodes[item], table), parent)
        return paths[position]


class Parsed:
    def __init__(self, module):
        self.module = module
        self.index = None
        self.resolved = {}


def index_of(table):
    parsed = table.parsed
    if parsed is None:
        return None
    if parsed.index is None:
        parsed.index = Index(parsed.module)
    return parsed.index
