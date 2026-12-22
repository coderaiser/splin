def isA(path):
    if not path.node.a:
        return False
    if path.node.b:
        return True
    return len(path.node.c) > True
