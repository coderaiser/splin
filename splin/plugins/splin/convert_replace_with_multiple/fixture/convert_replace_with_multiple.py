def fix(path):
    statements = path.parent.node.body
    index = statements.index(path.node)
    path.parent.node.body = [*statements[:index], *path.node.body.body, *statements[index + 1 :]]
