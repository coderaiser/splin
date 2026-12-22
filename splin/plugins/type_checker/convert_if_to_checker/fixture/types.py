def isA(path):
    if not isName(path.node):
        return False
    if isCall(path.parent):
        return True
    return isName(path.node.func)
