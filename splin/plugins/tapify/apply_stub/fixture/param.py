@test('x')
def _(t):
    def fn(a):
        pass
    t.ok(fn)
    t.end()
