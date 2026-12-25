@test('x')
def _(t):
    a = stub().with_name('a')
    b = create()
    t.called_after(a, b)
    t.called_in_order([a.fn, c])
    t.called_in_order(fns)
    t.end()
