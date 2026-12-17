def traverse():
    def visit(path):
        push(path)

    return {'Call': visit}
