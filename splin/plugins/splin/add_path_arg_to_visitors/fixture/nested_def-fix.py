def traverse(*, push):
    def visit(path):
        push(path)

    async def visit_async(path):
        await path.remove()

    return {'Call': visit, 'Name': visit_async}
