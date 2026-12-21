def _walk(node, extra):
    return _walk(node.next, 0) if node else node


_walk(root, 0)
