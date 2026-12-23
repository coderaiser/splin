def is_entry(node):
    if isinstance(node, (ast.Name, ast.Call)):
        return False
    return True
