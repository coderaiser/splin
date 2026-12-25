def report():
    return "Use 'rename(path, old, new)' instead of 'path.scope.rename(old, new)'"


def replace():
    return {'__a.scope.rename(__b, __c)': 'rename(__a, __b, __c)'}
