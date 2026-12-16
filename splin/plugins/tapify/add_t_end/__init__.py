from splin import template
from splin.operator import compare
from splin.plugins.tapify._statements import is_t_end
from splin.types import is_indented_block

TEMPLATES = ("test(__args)", "test.only(__args)", "test.skip(__args)")


def report():
    return "Add the missing 't.end()'"


def _is_test(function):
    return any(
        compare(decorator.decorator, text)
        for decorator in function.decorators
        for text in TEMPLATES
    )


def _is_missing(function):
    return (
        _is_test(function)
        and is_indented_block(function.body)
        and not any(is_t_end(statement) for statement in function.body.body)
    )


def traverse(*, push):
    def visit(path):
        if _is_missing(path.node):
            push(path)

    return {"FunctionDef": visit}


def fix(path):
    block = path.get("body")
    block.node.body = [*block.node.body, template("t.end()", statement=True)]
