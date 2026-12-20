import re
import sys

from splin.operator import remove
from splin.types import is_trailing_whitespace, simple_whitespace

name = 'remove-useless-comments'

TECHNICAL = re.compile(
    r'#\s*(?:noqa|type:|pragma\b|fmt:|isort:|pylint:|ty:|ruff:|pyright:|mypy:|pytype:|pyre-'
    r'|flake8:|yapf:|autopep8:|nosec|splin-)'
    r'|^#!'
    r'|coding[:=]\s*[-\w.]+',
    re.IGNORECASE,
)


def _is_useless(node):
    return node.comment is not None and not TECHNICAL.search(node.comment.value)


def report():
    return 'Remove the comment'


def traverse(*, push):
    def visit(path):
        if _is_useless(path.node):
            push(path)

    return {'TrailingWhitespace': visit, 'EmptyLine': visit}


def fix(path):
    if is_trailing_whitespace(path.node):
        path.node.comment = None
        path.node.whitespace = simple_whitespace()
    else:
        remove(path)


rules = {
    'remove-useless-comments': sys.modules[__name__],
}
