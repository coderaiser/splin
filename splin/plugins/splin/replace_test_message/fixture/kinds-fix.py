@test('splin/a: report with options: one')
def _(t):
    t.report_with_options('one', 'x', {})
    t.end()


@test('splin/a: no report: two')
def _(t):
    t.no_report('two')
    t.end()


@test('splin/a: no report with options: three')
def _(t):
    t.no_report_with_options('three', {})
    t.end()


@test('splin/a: transform: four')
def _(t):
    t.transform('four')
    t.end()


@test('splin/a: transform with options: five')
def _(t):
    t.transform_with_options('five', {})
    t.end()


@test('splin/a: no transform: six')
def _(t):
    t.no_transform('six')
    t.end()


@test('splin/a: no transform with options: seven')
def _(t):
    t.no_transform_with_options('seven', {})
    t.end()
