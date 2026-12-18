options = {
    'blacklist': blacklist,
}


def traverse(*, push):
    def visit(path):
        pattern = path.node.pattern
        result = optimize(pattern, whitelist, options)
        push(path)

    return {'Call': visit}
