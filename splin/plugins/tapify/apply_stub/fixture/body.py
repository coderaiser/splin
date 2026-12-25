@test('x')
def _(t):
    def fn():
        return 1

    async def x():
        a = 1
        return a

    async def y():
        return a + 1
    t.ok(fn)
    t.end()
