def traverse(*, list_store):
    def visit(path):
        list_store(path)

    return {'Import': visit}
