@test.only('a: b')
def _():
    t.end()


@test.only('c: d')
async def _():
    t.end()
