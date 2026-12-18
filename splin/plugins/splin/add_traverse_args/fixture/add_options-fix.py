def traverse(*, options):
    def visit(path):
        print(options.x)

    return {'Call': visit}
