@test('inside: with')
def _(t):
    with a():
        t.ok(1)
        t.end()


@test('no: with')
def _(t):
    t.ok(1)
    t.end()


@test('only: t.end')
def _(t):
    t.end()


@test('not: last')
def _(t):
    with a():
        t.ok(1)
    t.end()
    cleanup()


@test('no: t.end')
def _(t):
    with a():
        t.ok(1)
    t.ok(2)


@test('inside: nested with')
def _(t):
    with a():
        with b():
            t.end()
    t.end()
