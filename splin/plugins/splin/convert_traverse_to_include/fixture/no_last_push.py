def traverse(*, push):
    def visit(path):
        if x:
            return
        push(path)
        path.stop()

    return {'Name': visit}
