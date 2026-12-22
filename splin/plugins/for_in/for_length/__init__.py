from splin.plugins.for_in._index import is_element_of, length_of, range_of, replace_loop


def report():
    return "Use 'for item in' instead of index"


def include():
    return ['For']


def filter(path):
    items = length_of(range_of(path.node))
    return bool(items) and is_element_of(path, items)


def fix(path):
    replace_loop(path)
