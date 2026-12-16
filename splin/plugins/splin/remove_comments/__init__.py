from splin import operator
from splin.types import is_trailing_whitespace, simple_whitespace


def report():
    return "Remove the comment"


def traverse(*, push):
    def visit(path):
        if path.node.comment is not None:
            push(path)

    return {"TrailingWhitespace": visit, "EmptyLine": visit}


def fix(path):
    if is_trailing_whitespace(path.node):
        path.node.comment = None
        path.node.whitespace = simple_whitespace()
    else:
        operator.remove(path)
