from splin.plugins.tapify._statements import has_t_end_inside_with, is_t_end
from splin.types import is_with


def report():
    return "Avoid useless 't.end()'"


def _is_redundant_after_with(body):
    return (
        len(body) > 1
        and is_t_end(body[-1])
        and is_with(body[-2])
        and has_t_end_inside_with(body[-2])
    )


def traverse(*, push):
    def visit(block):
        body = block.node.body
        ends = [index for index, statement in enumerate(body) if is_t_end(statement)]
        if len(ends) > 1:
            push(block.get(f'body.{ends[-1]}'))
        elif _is_redundant_after_with(body):
            push(block.get(f'body.{len(body) - 1}'))

    return {'IndentedBlock': visit}


def fix(path):
    block = path.parent
    block.node.body = [statement for statement in block.node.body if statement != path.node]
