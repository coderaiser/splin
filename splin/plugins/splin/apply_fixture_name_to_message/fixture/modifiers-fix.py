@test.only('plugin: array')
def _(t):
    t.transform('array')
    t.end()


@test.skip('plugin: array')
def _(t):
    t.transform('array')
    t.end()


@other('plugin: zzz')
@test('plugin: array')
def _(t):
    def run():
        t.transform('array')

    run()
    t.end()


@test('array')
def _(t):
    t.transform('array')
    t.end()
