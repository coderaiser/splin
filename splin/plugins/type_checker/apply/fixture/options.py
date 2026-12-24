def is_a(node):
    return isName(node, value='a')


def is_not_b(path):
    if not isName(path.node.func, value='b'):
        return False

    return True


def is_this(path):
    return isName(path, value='this')


def is_parent_name(path):
    return isName(path.parent, value='a')


def is_child(path):
    name = 'c'
    child = path.get('value')
    return isName(child, value=name)


def is_option_or_call(path):
    return isCall(path.node) or isInteger(path.node.value, value='1')
