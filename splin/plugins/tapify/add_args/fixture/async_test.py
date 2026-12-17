@test('a: b')
async def _():
    t.end()


@test('c: d')
async def _(t):
    t.end()
