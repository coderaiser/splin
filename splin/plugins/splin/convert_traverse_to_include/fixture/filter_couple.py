def traverse(*, push):
    def visit(path):
        if x:
            return
        push(path)

    return {'Name': visit, 'Call': push}
