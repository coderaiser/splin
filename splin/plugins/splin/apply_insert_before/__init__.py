def report():
    return "Use 'insert_before(path, node)' instead of 'path.insert_before(node)'"


def replace():
    return {'__a.insert_before(__b)': 'insert_before(__a, __b)'}
