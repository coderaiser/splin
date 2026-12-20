def traverse(*, push):
    def visit(path):
        left = path.node.left
        if not is_name(left):
            return
        if left.value == 'exports':
            return
        push(path)

    return {'Assign': visit}
