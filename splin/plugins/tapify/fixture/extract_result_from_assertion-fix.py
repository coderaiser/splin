def f(t):
    result = g(1)
    t.equal(result, 2)
    expected = [1, 2]
    t.deep_equal(a, expected)
    t.end()
