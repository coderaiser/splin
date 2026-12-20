def include():
    return ['Assign']


def filter(path):
    left = path.node.left
    if not is_name(left):
        return False
    if left.value == 'exports':
        return False
    return True
