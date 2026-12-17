@test('a: b')
def _():
    pass


@test('c: d')
def _(t):
    t.end()


def helper():
    t.end()


@other('e: f')
def _():
    t.end()
