def report():
    return "Use 'replace_with(path, node)' instead of 'path.replace_with(node)'"


def replace():
    return {'__a.replace_with(__b)': 'replace_with(__a, __b)'}
