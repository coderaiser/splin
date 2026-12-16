import ast
import textwrap

from splin import operator
from splin.types import is_simple_string


def report():
    return "Remove the useless 'dedent'"


def _is_useless(call):
    argument = call.args[0].value
    if not is_simple_string(argument):
        return False
    text = ast.literal_eval(argument.value)
    return isinstance(text, str) and textwrap.dedent(text) == text


def traverse(*, push):
    def visit(path):
        if _is_useless(path.node):
            push(path)

    return {"dedent(__a)": visit}


def fix(path):
    operator.replace_with(path, path.node.args[0].value)
