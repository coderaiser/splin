from splin.plugins.tapify._statements import is_t_end


def report():
    return "Avoid useless 't.end()'"


def traverse(*, push):
    def visit(block):
        ends = [index for index, statement in enumerate(block.node.body) if is_t_end(statement)]
        if len(ends) > 1:
            push(block.get(f"body.{ends[-1]}"))

    return {"IndentedBlock": visit}


def fix(path):
    block = path.parent
    block.node.body = [statement for statement in block.node.body if statement != path.node]
