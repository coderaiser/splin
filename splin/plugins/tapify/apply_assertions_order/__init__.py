from splin.plugins.tapify._statements import is_t_call, is_t_end


def report():
    return "Use the assertion before the other statements and 't.end()'"


def _find(body, index):
    if index < 1 or is_t_call(body[index - 1]):
        return None
    for position in range(index - 2, -1, -1):
        if is_t_call(body[position]):
            return position
    return None


def traverse(*, push):
    def visit(block):
        body = block.node.body
        for index, statement in enumerate(body):
            if is_t_end(statement) and _find(body, index) is not None:
                push(block.get(f"body.{index}"))

    return {"IndentedBlock": visit}


def fix(path):
    block = path.parent
    body = block.node.body
    index = body.index(path.node)
    position = _find(body, index)
    block.node.body = [
        *body[:position],
        body[index - 1],
        *body[position : index - 1],
        *body[index:],
    ]
