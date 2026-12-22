from splin import template
from splin.operator import get_binding, replace_with
from splin.types import is_name, type_of

CALLS = {'ListComp': 'list', 'SetComp': 'set'}


def report():
    return 'Remove useless comprehension'


def include():
    return ['ListComp', 'SetComp']


def filter(path):
    node = path.node
    loop = node.for_in
    if loop.ifs or loop.inner_for_in or loop.asynchronous:
        return False
    item = node.elt
    if not is_name(item) or not is_name(loop.target) or item.value != loop.target.value:
        return False
    return not get_binding(path, CALLS[type_of(node)])


def fix(path):
    call = CALLS[type_of(path.node)]
    replace_with(path, template(f'{call}(__a)', {'__a': path.node.for_in.iter}))
