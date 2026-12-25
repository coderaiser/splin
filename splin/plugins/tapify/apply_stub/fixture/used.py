@test('x')
def _(t):
    def run():
        return fn()

    def fn():
        pass
    t.ok(run)
    t.end()
