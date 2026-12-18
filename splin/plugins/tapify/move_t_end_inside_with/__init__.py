from splin.plugins.tapify._statements import has_t_end_inside_with, is_t_end
from splin.types import is_with


def report():
    return "Move 't.end()' inside the 'with' block"


def _is_movable(body):
    return (
        len(body) > 1
        and is_t_end(body[-1])
        and is_with(body[-2])
        and not has_t_end_inside_with(body[-2])
    )


def traverse(*, push):
    def visit(block):
        if _is_movable(block.node.body):
            push(block)

    return {'IndentedBlock': visit}


def fix(path):
    *rest, statement, end = path.node.body
    inner = path.get(f'body.{len(rest)}.body')
    inner.node.body = [*inner.node.body, end]
    path.node.body = [*rest, statement]
