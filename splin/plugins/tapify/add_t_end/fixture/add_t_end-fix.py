@test('a: b')
def _(t):
    t.equal(1, 1)
    t.end()


@test.only('c: d', timeout=1)
def _(t):
    t.ok(1)
    t.end()
