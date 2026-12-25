@test('x')
def _(t):
    def fn():
        pass

    async def load():
        return 1

    async def fail():
        raise RuntimeError('x')

    async def wait():
        pass
    def inline(): pass
    t.ok(fn)
    t.end()
