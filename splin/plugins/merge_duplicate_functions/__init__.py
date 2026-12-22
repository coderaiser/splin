import sys

from splin import template
from splin.operator import is_identical, is_referenced, replace_with
from splin.types import is_function_def, is_indented_block, is_module, is_simple_statement_line

name = 'merge-duplicate-functions'


def report(path):
    return f"Merge duplicate function '{path.node.name.value}'"


def _is_candidate(path):
    node = path.node
    if not is_function_def(node) or node.decorators or not is_indented_block(node.body):
        return False
    body = node.body.body
    is_short = len(body) == 1 and is_simple_statement_line(body[0])
    return not is_short and not is_referenced(path, node.name.value)


def _is_same(one, other):
    if bool(one.asynchronous) != bool(other.asynchronous):
        return False
    pairs = [(one.params, other.params), (one.body, other.body), (one.returns, other.returns)]
    return all(is_identical(first, second) for first, second in pairs)


def _original(path):
    module = path.parent
    index = module.node.body.index(path.node)
    for before in range(index):
        other = module.get(f'body.{before}')
        if _is_candidate(other) and _is_same(other.node, path.node):
            return other.node.name.value
    return None


def include():
    return ['FunctionDef']


def filter(path):
    is_top = is_module(path.parent.node)
    return is_top and _is_candidate(path) and _original(path) is not None


def fix(path):
    text = f'{path.node.name.value} = {_original(path)}'
    replace_with(path, template(text, statement=True))


rules = {
    'merge-duplicate-functions': sys.modules[__name__],
}
