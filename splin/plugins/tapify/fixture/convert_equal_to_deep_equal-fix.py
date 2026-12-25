expected = [1]
t.deep_equal(a, expected)
t.deep_equal({}, a, 'message')
expected = (1, 2)
t.deep_equal(a, expected)
