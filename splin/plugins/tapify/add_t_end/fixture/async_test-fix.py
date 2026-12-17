@test("a: b")
async def _(t):
    t.equal(1, 1)
    t.end()


@test("c: d")
async def _(t):
    t.end()
