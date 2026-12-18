def traverse():
    def visit(path):
        list_store(path)

    return {'Import': visit}
