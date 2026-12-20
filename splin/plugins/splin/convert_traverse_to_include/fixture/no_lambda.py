def traverse(*, push):
    return {
        'Name': lambda path: other(path),
        'Call': lambda path, extra: push(path),
        'Dict': lambda path: push(other),
    }
