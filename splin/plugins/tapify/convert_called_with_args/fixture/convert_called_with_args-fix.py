def f(t):
    t.called_with(fn, [1])
    t.called_with(fn, ['a'], 'x')
