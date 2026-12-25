@test('x')
def _(t):
    args = 1
    t.called_with(fn, [[args]])
    t.end()
