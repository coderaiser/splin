@test('a')
def _():
    t.end()


@test.only('b')
def _():
    t.equal(1, 1)
    t.end()


@test.skip('c')
def _():
    t.end()
