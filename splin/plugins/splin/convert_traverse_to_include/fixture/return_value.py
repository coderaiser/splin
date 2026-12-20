def traverse(*, push):
    def visit(path):
        if x:
            return path.stop()
        push(path)

    return {'Name': visit}
