@test('a: b')
def _(t):
    fn = stub()
    fn()
    t.end()
