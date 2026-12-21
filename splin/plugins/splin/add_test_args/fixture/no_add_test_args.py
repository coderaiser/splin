@test('a')
def _(t):
    t.end()


@test('b')
def _(assert_):
    t.end()


@test('c')
def _():
    pass


@test('d')
def _():
    t = make()
    t.end()


@test('e')
def _(*, t):
    t.end()


@other('f')
def _():
    t.end()


def helper():
    t.end()
