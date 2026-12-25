@test('x')
def _(t):
    t.called_with(fn, [1])
    t.called_with(fn, expected)
    x = t.called_with(fn, [[1]])
    t.equal(a, b)
    t.end()
