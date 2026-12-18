def traverse(*, push):
    def visit(*args):
        push(path)

    return {
        'Call': lambda *args: path,
        'Name': lambda **kwargs: path,
        'Arg': visit,
    }
