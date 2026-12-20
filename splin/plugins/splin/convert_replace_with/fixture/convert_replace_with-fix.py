def fix(path):
    node = path.node
    replace_with(path, node)
    replace_with(path.parent, node)
    replace_with(path.get('body.0'), build(node, flag=True))
    replace_with(path, node=path.node)
