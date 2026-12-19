from tapify import test
@test('a: b')
def _(t):
    t.equal(1, 1)
    t.end()


@test('c: d', timeout=1)
def _(t):
    t.ok(1)
    t.end()
