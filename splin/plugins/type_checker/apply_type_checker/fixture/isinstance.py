def is_target(node):
    return isinstance(node.func, (ast.Name, ast.Attribute))


def is_call(node):
    return isinstance(node, cst.Call) or isinstance(node.value, libcst.Name)
