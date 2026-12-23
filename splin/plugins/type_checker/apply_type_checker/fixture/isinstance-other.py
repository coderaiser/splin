def constant(node):
    return isinstance(node, ast.Constant)


def builtin(node):
    return isinstance(node, str)


def local(node):
    return isinstance(node, Name)


def other(node):
    return isinstance(other, ast.Name)


def keyword(node):
    return isinstance(node, class_or_tuple=ast.Name)
