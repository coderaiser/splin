@test('a')
async def _():
    equal = compare
    equal(a, b)


@test('b')
def _():
    equal(a, b)
