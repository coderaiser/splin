def fix(path):
    statements = path.parent.node.body
    index = statements.index(path.node)
    path.parent.node.body = [*statements[:index], *statements[index + 2 :]]


def short(path):
    index = 0
    path.parent.node.body = [*statements[:index], *new, *statements[index + 1 :]]


def moved(path):
    statements = other
    index = statements.index(path.node)
    path.parent.node.body = [*statements[:index], *new, *statements[index + 1 :]]


def position(path):
    statements = path.parent.node.body
    index = 1
    path.parent.node.body = [*statements[:index], *new, *statements[index + 1 :]]


def compound(path):
    if path:
        pass
    index = statements.index(path.node)
    path.parent.node.body = [*statements[:index], *new, *statements[index + 1 :]]


def keep(path):
    statements = path.parent.node.body
    index = statements.index(path.node)
    path.parent.node.body = [*statements[:index], *[], *statements[index + 1 :]]
    return statements


def other(path):
    path.parent.node.body = [*statements[:index], *new, *statements[index + 1 :]]
