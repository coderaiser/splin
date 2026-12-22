import re
import sys

from splin.operator import remove
from splin.types import SimpleWhitespace, isTrailingWhitespace

name = 'remove-useless-comments'

TECHNICAL = re.compile(
    r'#\s*(?:noqa|type:|pragma\b|fmt:|isort:|pylint:|ty:|ruff:|pyright:|mypy:|pytype:|pyre-'
    r'|flake8:|yapf:|autopep8:|nosec|splin-)'
    r'|^#!'
    r'|coding[:=]\s*[-\w.]+',
    re.IGNORECASE,
)


def report():
    return 'Remove the comment'


def traverse(*, push):
    def visit(path):
        if _is_useless(path.node):
            push(path)

    return {'TrailingWhitespace': visit, 'EmptyLine': visit}


def fix(path):
    if isTrailingWhitespace(path.node):
        path.node.comment = None
        path.node.whitespace = SimpleWhitespace()
        return

    remove(path)


def _is_useless(node):
    return node.comment is not None and not TECHNICAL.search(node.comment.value)


rules = {
    'remove-useless-comments': sys.modules[__name__],
}
