def f(t):
    t.equal(fn.call_count, 1)
    t.equal(fn.call_count, 1, 'x')
