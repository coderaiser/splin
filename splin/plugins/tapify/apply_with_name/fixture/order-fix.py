@test('x')
def _(t):
    a = stub().with_name('a')
    b = stub().returns(1).with_name('b')
    c = stub().with_name('c')
    t.called_before(a, b)
    t.called_in_order([c, a])
    t.end()
