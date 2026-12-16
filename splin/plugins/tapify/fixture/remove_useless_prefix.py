import tapify


@tapify.test('a: b')
def _(t):
    t.end()
