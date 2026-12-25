@test('x')
def _(t):
    t.called_with(fn, [1, {'a': 2}])
    t.end()
