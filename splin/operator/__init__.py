from splin import babel

__all__ = ["bind", "compare", "replace_with", "traverse"]


def compare(node, template):
    return babel.match(template, getattr(node, "node", node)) is not None


def replace_with(path, node):
    return path.replace_with(node)


def _bind_one(key, visitor):
    if key.isidentifier():
        return {key: visitor}

    def visit(path):
        if babel.match(key, path.node) is not None:
            visitor(path)

    return {babel.root_name(key): visit}


def bind(visitors):
    return [_bind_one(key, visitor) for key, visitor in visitors.items()]


def traverse(path, visitors):
    for bound in bind(visitors):
        babel.traverse(path.node, bound)
