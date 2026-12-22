def filter(path):
    return isName(path.node) and isCall(path.node)
