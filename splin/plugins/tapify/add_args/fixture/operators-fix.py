@test('a')
async def _(t):
    t.deep_equal(a, b)
    check(a)
