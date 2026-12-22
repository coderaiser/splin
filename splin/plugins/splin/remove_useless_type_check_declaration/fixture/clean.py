def _is_name(node):
    return type_of(node) == 'Unknown'


def _is_call(node, other):
    return type_of(node) == 'Call'


def _is_other(node):
    return type_of(other) == 'Call'


def _check(node):
    return check(node)


def _is_two(node):
    node = node.value
    return type_of(node) == 'Call'


def _is_nothing(node):
    return


def _is_pass(node):
    pass


def _is_long(node):
    if node:
        pass
    return type_of(node) == 'Call'


def _is_attribute(node):
    return type_of(node) == node.kind


def _is_wrapped(node):
    return node.value(node)
