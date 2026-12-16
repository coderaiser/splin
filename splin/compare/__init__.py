from splin.babel import match, root_name

__all__ = ["compare", "match", "root_name"]


def compare(node, template):
    return match(template, getattr(node, "node", node)) is not None
