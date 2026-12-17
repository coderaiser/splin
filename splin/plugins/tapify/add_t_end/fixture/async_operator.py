@test("a: b")
async def _(t):
    await t.progress("x", {"i": 1})
