def f(t):
    result = calls[0].node.func.value
    t.equal(result, expected)
    t.end()
