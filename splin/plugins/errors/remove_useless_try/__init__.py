from splin.types import is_indented_block, is_simple_statement_line, type_of


def _index(statements, node):
    return next(i for i, statement in enumerate(statements) if statement == node)


def report():
    return "Remove useless 'try'"


def include():
    return ['Try']


def _is_raise(handler):
    body = handler.body
    if not is_indented_block(body) or len(body.body) != 1:
        return False
    line = body.body[0]
    if not is_simple_statement_line(line) or len(line.body) != 1:
        return False
    small = line.body[0]
    return type_of(small) == 'Raise' and not small.exc


def filter(path):
    node = path.node
    if node.orelse or node.finalbody or not is_indented_block(node.body):
        return False
    return bool(node.handlers) and all(_is_raise(handler) for handler in node.handlers)


def fix(path):
    node = path.node
    statements = path.parent.node.body
    index = _index(statements, node)
    body = list(node.body.body)
    body[0].leading_lines = node.leading_lines
    path.parent.node.body = [*statements[:index], *body, *statements[index + 1 :]]
