@test.only('a: b')
def _(t):
    t.end()


@test.only('c: d')
async def _(t):
    t.end()
