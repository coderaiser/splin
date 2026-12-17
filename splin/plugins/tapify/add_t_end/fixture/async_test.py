@test("a: b")
async def _(t):
    t.equal(1, 1)


@test("c: d")
async def _(t):
    t.end()
