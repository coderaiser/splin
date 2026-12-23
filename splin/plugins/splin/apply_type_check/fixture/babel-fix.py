from splin import babel


def compare(node, template):
    if not isName(node):
        return False
    return isExpr(template.body[0])
