def report():
    return "Use 'insert_after(path, node)' instead of 'path.insert_after(node)'"


def replace():
    return {'__a.insert_after(__b)': 'insert_after(__a, __b)'}
