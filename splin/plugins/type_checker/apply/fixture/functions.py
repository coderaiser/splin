def is_sign(a):
    return a == '+'


def is_foo(path):
    if not is_sign(path.node.value) or path.node.comma:
        return False

    if len(path.node.elements) > 2:
        return False

    if isFunctionDef(path):
        return True

    return not is_sign(path.node.key) and isName(path.node.name)
