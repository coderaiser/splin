from splin import babel
from splin.compare import compare, match, root_name

__all__ = ["bind", "compare", "extract", "remove", "replace_with", "traverse"]


def extract(node, template):
    return match(template, getattr(node, "node", node))


def remove(path):
    return path.remove()


def replace_with(path, node):
    return path.replace_with(node)


def _bind_one(key, visitor):
    if key.isidentifier():
        return {key: visitor}

    def visit(path):
        if match(key, path.node) is not None:
            visitor(path)

    return {root_name(key): visit}


def bind(visitors):
    return [_bind_one(key, visitor) for key, visitor in visitors.items()]


def traverse(path, visitors):
    for bound in bind(visitors):
        babel.traverse(path.node, bound)
