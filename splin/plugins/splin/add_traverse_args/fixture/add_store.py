def traverse(*, push):
    def visit(path):
        name = path.node.name
        store('name', name)
        push(path)

    return {'Import': visit}
