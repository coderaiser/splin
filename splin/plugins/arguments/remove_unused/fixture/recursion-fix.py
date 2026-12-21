def _walk(node):
    return _walk(node.next) if node else node


_walk(root)
