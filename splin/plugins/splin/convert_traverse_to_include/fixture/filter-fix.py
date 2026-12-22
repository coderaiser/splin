def include():
    return ['Assign']


def filter(path):
    left = path.node.left
    if not isName(left):
        return False
    if left.value == 'exports':
        return False
    return True
