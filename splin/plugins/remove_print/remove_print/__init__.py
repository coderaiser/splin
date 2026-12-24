from splin.operator import createTypeChecker, remove
from splin.operator import traverse as walk


def report():
    return "Unexpected 'print()'"


def include():
    return ['Expr']


def fix(path):
    remove(path)


def _has_effect(path):
    found = []
    for arg in range(len(path.node.value.args)):
        walk(path.get(f'value.args.{arg}'), {'Call': found.append, 'Await': found.append})
    return bool(found)


filter = createTypeChecker(
    [
        ('-: node.value -> !Call',),
        ('-: node.value.func -> !Name',),
        ('-: node.value.func.value', '!=', 'print'),
        ('-', _has_effect),
        ('+: node.value.func -> Name',),
    ]
)
