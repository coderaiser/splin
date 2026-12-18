@test('flatlint: convert-comma-to-semicolon: no report: array')
def _(t):
    t.no_report('array')
    t.end()


@test('flatlint: convert-comma-to-semicolon: no report: array')
def _(t):
    t.no_report('array')
    t.end()


@test('flatlint: convert-comma-to-semicolon: report: array')
def _(t):
    t.report('array', 'Avoid using...')
    t.end()


@test('flatlint: convert-comma-to-semicolon: transform: array')
def _(t):
    t.transform('array')
    t.end()


@test('flatlint: convert-comma-to-semicolon: no transform: array')
def _(t):
    t.no_transform('array')
    t.end()
