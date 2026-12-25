def f(t):
    t.called_with_no_args(fn)
    t.called_with(fn, [1], 'x')
    t.not_called(fn)
