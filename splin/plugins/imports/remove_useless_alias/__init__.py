from splin.operator import createTypeChecker, is_quoted, is_referenced, scope_of


def report(path):
    return f"Remove useless alias of '{path.node.name.value}'"


def include():
    return ['ImportAlias']


def fix(path):
    path.node.asname = None


def _keeps_name(node):
    return node.name.value == node.asname.name.value


def _is_used(path):
    scope, name = scope_of(path), path.node.name.value
    return is_referenced(scope, name) or is_quoted(scope, name)


filter = createTypeChecker(
    [
        ('-: node.asname -> -',),
        ('-: node.name -> !Name',),
        ('-: node -> !', _keeps_name),
        ('+', _is_used),
    ]
)
