def is_foo(path):
    if isDecorator(path.parent):
        return True

    if not isCall(path.parent):
        return False

    return path.parent.node.func.value == 'component'
