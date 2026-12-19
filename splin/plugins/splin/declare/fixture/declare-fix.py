from splin.operator import compare
def match():
    return {'x': lambda path: compare(path.node, 'y')}
