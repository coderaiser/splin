def f(t):
    t.equal(calls[0].node.func.value, expected)
    t.end()
