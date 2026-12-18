def traverse(*, push):
    def visit(path):
        value = path.node.value
        if value == './index.py':
            push(path)
            return
        if value == '../lib/index.py':
            push(path)

    return {'Import': visit}
