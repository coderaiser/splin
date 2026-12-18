def traverse(*, push):
    return {
        'Call': lambda path: print(path),
        'Name': lambda path: path.remove(),
    }
