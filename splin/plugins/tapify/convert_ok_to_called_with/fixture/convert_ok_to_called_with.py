def f(t):
    t.ok(fn.called_with())
    t.ok(fn.called_with(1), 'x')
    t.not_ok(fn.called)
