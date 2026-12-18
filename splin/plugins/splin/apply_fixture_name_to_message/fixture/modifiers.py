@test.only('plugin: xxx')
def _(t):
    t.transform('array')
    t.end()


@test.skip('plugin: yyy')
def _(t):
    t.transform('array')
    t.end()


@other('plugin: zzz')
@test('plugin: xxx')
def _(t):
    def run():
        t.transform('array')

    run()
    t.end()


@test('hello')
def _(t):
    t.transform('array')
    t.end()
