def fix(path):
    statements = 1; other = 2
    index = statements.index(path.node)
    path.parent.node.body = [*statements[:index], *new, *statements[index + 1 :]]
