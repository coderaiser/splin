from splin import babel


def compare(node, template):
    if babel.type_of(node) != 'Name':
        return False
    return babel.type_of(template.body[0]) == 'Expr'
