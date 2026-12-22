def f(t):
    result = calls[0].get('args.1.value').node.value
    expected = 'b'
    t.equal(result, expected)
    t.end()
