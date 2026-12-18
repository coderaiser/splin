def traverse(*, push):
    def visit():
        push(path)

    async def visit_async():
        await path.remove()

    return {'Call': visit, 'Name': visit_async}
