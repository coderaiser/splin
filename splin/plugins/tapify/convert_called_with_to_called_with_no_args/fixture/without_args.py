def f(t):
    t.called_with(fn)
    t.called_with(fn, [])
    t.called_with(fn, [], 'x')
