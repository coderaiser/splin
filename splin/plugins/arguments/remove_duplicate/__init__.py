from splin.operator import remove


def report(path):
    return f"Duplicate argument '{path.node.name.value}'"


def include():
    return ['Param']


def filter(path):
    params = path.parent.node
    name = path.node.name.value
    before = list(params.params)
    if path.node not in before:
        return False
    return any(item.name.value == name for item in before[: before.index(path.node)])


def fix(path):
    remove(path)
