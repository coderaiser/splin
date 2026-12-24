def is_foo(path):
    if not isName(path.node.target) or not is_function(path):
        return False

    return True


def is_bar(path):
    node, scope = path.node, path.scope
    if isName(node.elements[0]):
        return True

    if node.kind != 'const':
        return False

    return isName(node) or is_string(scope) or has_name(node.name)


def is_baz(path):
    if not (path.node.kind == 'a'):
        return False

    return not path.node.a and not is_string(path) and isCall(path.parent)


def is_neither(path):
    if not (path.node.a and path.node.b):
        return False

    return True


def is_none(path):
    if path.node.skip:
        return False

    return not (path.node.a or path.node.b)


def is_compared(path):
    if not path.node.a > 1:
        return True

    return bool(path.node.b)
