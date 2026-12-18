@test('flatlint: convert-comma-to-semicolon: no report: array')
def _(t):
    t.no_report('array')
    t.end()


@test('flatlint: convert-comma-to-semicolon: no report: xxx')
def _(t):
    t.no_report('array')
    t.end()


@test('flatlint: convert-comma-to-semicolon: report: xxx')
def _(t):
    t.report('array', 'Avoid using...')
    t.end()


@test('flatlint: convert-comma-to-semicolon: transform: xxx')
def _(t):
    t.transform('array')
    t.end()


@test('flatlint: convert-comma-to-semicolon: no transform: xxx')
def _(t):
    t.no_transform('array')
    t.end()
