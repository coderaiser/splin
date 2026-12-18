def traverse(*, push):
    def visit(path):
        push(path)

    return {'Call': visit}
