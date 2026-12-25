@test('x')
def _(t):
    a = stub()
    b = stub().returns(1)
    c = stub()
    t.called_before(a, b)
    t.called_in_order([c, a])
    t.end()
