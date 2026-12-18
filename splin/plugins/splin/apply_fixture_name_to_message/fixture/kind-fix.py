@test('plugin: report: array')
def _(t):
    t.report('array', 'Avoid using...')
    t.end()


@test('plugin: no report: array')
def _(t):
    t.no_report('array')
    t.end()


@test('plugin: report: array')
def _(t):
    t.report('array', 'Avoid using...')
    t.end()


@test('plugin: no transform: array')
def _(t):
    t.no_transform('array')
    t.end()


@test('plugin: transform: array')
def _(t):
    t.transform('array')
    t.end()


@test('transform: array')
def _(t):
    t.transform('array')
    t.end()
