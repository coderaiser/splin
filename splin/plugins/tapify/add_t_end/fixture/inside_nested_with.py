@test('a: b')
def _(t):
    with a():
        with b():
            t.ok(1)
            t.end()
