@test.skip('a: b', timeout=1)
def _():
    t.end()


@test.skip('c: d')
async def _():
    t.end()
