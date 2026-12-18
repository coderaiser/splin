def report():
    return "Use 'remove(path)' instead of 'path.remove()'"


def replace():
    return {'__a.remove()': 'remove(__a)'}
