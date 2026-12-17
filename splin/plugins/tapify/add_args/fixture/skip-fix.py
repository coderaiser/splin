@test.skip('a: b', timeout=1)
def _(t):
    t.end()


@test.skip('c: d')
async def _(t):
    t.end()
