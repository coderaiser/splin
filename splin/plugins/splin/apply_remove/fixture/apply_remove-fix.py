def fix(path):
    remove(path)


def chained(path):
    remove(path.get('body.0'))
    remove(path.parent.node)
