@test('a')
def _(t):
    t.end()


@test.only('b')
def _(t):
    t.equal(1, 1)
    t.end()


@test.skip('c')
def _(t):
    t.end()
