@test('x')
def _(t):
    args = [1, {'a': 2}]
    t.called_with(fn, args)
    t.end()
