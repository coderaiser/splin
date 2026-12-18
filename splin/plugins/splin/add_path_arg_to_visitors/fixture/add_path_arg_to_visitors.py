def traverse(*, push):
    return {
        'Call': lambda: print(path),
        'Name': lambda: path.remove(),
    }
