def is_aliased(path):
    node = path.node
    current = node.value
    if not current:
        return False

    return isName(current)


def is_path_alias(path):
    name_path = path.get('name')
    first, second = path.node.body
    child = path.get('value')
    if len(path.node.args) > 2:
        return False

    if not name_path.node.value == 'a':
        return False

    if child.node.star:
        return False

    return isName(first) or isCall(second.func) or isName(child) or isCall(name_path)


def is_guarded(path):
    callee_path = path.get('func')
    object_path = callee_path.get('value')
    if path.node.value and path.node.value.func:
        return True

    return isCall(object_path)


def is_listed(path):
    return path.node.elements[0].value and path.node.b


if debug:
    pass


def is_copy(path):
    child = path.get('body')
    copy = child
    if not copy.node.a:
        return False

    return isName(copy) or bool(path.node.b)
