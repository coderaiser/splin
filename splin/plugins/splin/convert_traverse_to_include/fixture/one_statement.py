def traverse(*, push):
    def visit(path):
        push(path)

    return {'Name': visit}
