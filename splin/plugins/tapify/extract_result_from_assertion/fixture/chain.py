def f(t):
    t.equal(calls[0].get('args.1.value').node.value, 'b')
    t.end()
