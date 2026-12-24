def is_droppable(arg):
    return type_of(arg.value) in ('Float', 'Integer')


def is_target(node):
    return isinstance(node.func, (ast.Name, ast.Attribute))


def is_call(node):
    return isinstance(node, cst.Call) or isinstance(node.value, libcst.Name)


def is_not_target(node):
    if isinstance(node, (ast.Name, ast.Call)):
        return False

    return True


def is_name(a):
    return type_of(a) == 'Name'


def is_other(a):
    if type_of(a) != 'Name':
        return False

    if type_of(a) not in ('Call', 'List'):
        return False

    return isCall(a)


def check(a):
    return isCall(a)
