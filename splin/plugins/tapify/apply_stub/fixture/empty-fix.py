@test('x')
def _(t):
    fn = stub()

    load = stub().resolves(1)

    fail = stub().rejects(RuntimeError('x'))

    wait = stub().resolves(None)
    inline = stub()
    t.ok(fn)
    t.end()
