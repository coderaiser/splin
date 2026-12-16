from splin import babel

__all__ = ["bind", "compare", "extract", "remove", "replace_with", "traverse"]


def extract(node, template):
    return babel.match(template, getattr(node, "node", node))


def compare(node, template):
    return extract(node, template) is not None


def remove(path):
    return path.remove()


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
