@test('a: b')
def _(t):
    with open('x') as f:
        t.ok(f)
        t.end()
