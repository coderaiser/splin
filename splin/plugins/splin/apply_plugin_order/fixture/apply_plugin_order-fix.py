from splin import template

NAMES = ('a', 'b')


def _make(name):
    return template(name)


CALLS = _make('f()')


def report():
    return 'Use call'


def include():
    return ['Name']


def filter(path):
    return _is_name(path.node)


def fix(path):
    path.replace_with(CALLS)


def _wrap(function):
    return function


def _key(node):
    return node.value


@_wrap
def _is_name(node):
    return _key(node) in NAMES


class _Found:
    pass
