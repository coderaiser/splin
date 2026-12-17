from splin.babel import get_template_values, root_name

__all__ = ["compare", "get_template_values", "root_name"]


def compare(node, template):
    return get_template_values(node, template) is not None
