def fix(path):
    path.remove()


def chained(path):
    path.get('body.0').remove()
    path.parent.node.remove()
