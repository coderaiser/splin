@test.only('splin/a: no transform: name')
def _(t):
    def check():
        t.transform('name')

    check()
    t.end()


@test.skip('splin/a: report: name')
def _(t):
    t.transform('name')
    t.end()
