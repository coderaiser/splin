import tapify

test = 1


@tapify.test('a: b')
def _(t):
    t.end()
