@test('plugin: report')
def _(t):
    t.report('array', 'Avoid using...')
    t.end()


@test('plugin: no report')
def _(t):
    t.no_report('array')
    t.end()


@test('plugin: report old_name')
def _(t):
    t.report('array', 'Avoid using...')
    t.end()


@test('plugin: no transform old_name')
def _(t):
    t.no_transform('array')
    t.end()


@test('plugin: transform keeps the structure')
def _(t):
    t.transform('array')
    t.end()


@test('transform old_name')
def _(t):
    t.transform('array')
    t.end()
