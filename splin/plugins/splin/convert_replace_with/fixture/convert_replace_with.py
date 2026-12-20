def fix(path):
    node = path.node
    path.replace_with(node)
    path.parent.replace_with(node)
    path.get('body.0').replace_with(build(node, flag=True))
    path.replace_with(node=path.node)
