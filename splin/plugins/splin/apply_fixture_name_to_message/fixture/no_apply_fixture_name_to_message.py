@test('plugin: report: array')
def _(t):
    t.report('array', 'Avoid using...')
    t.end()


@test('plugin: array: extra')
def _(t):
    t.transform('array')
    t.end()


@test('plugin: xxx')
def _(t):
    t.report('report', 'Avoid using...')
    t.transform('transform')
    t.no_report('')
    t.no_report('f()')
    t.no_report(name)
    t.no_report(b'bytes')
    t.no_report(f'{name}')
    t.report('array')
    t.ok(1)
    t.end()


@test('')
def _(t):
    t.transform('array')


@test(f'plugin: {name}')
def _(t):
    t.transform('array')


@test('plugin: xxx', 1)
def _(t):
    t.transform('array')


@test()
def _(t):
    t.transform('array')


@test
def _(t):
    t.transform('array')


@other('plugin: xxx')
def _(t):
    t.transform('array')


def plain(t):
    t.transform('array')


class A:
    def method(self, t):
        t.transform('array')


t.transform('array')
