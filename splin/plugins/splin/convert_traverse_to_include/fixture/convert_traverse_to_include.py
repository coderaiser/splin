def traverse(*, push):
    return {
        'Name': push,
        'Call': lambda path: push(path),
    }
