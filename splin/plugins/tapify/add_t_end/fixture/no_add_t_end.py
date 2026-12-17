@test('a: b')
def _(t):
    t.equal(1, 1)
    t.end()


def helper(t):
    t.ok(1)


@test('e: f')
def _(t): pass
