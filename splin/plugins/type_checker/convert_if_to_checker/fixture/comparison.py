def isA(path):
    if len(path.node.args) != 1:
        return False
    if path.node.value == "a":
        return True
    return False
