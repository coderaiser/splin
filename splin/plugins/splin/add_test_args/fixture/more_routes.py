from tapify import test


@test('a: b')
def _(t, /):
    t.end()
