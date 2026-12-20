@test('splin/a: report: one')
def _(t):
    t.report('one', 'x')
    t.end()


@test('splin/a: report with options: one')
def _(t):
    t.report_with_options('one', 'x', {})
    t.end()


@test('splin/a: no report: one: transform')
def _(t):
    t.no_report('one')
    t.end()


@test('splin/a: no transform with options: one')
def _(t):
    t.no_transform_with_options('one', {})
    t.end()


@test('splin/a: just a title')
def _(t):
    t.transform('one')
    t.end()


@test(TITLE)
def _(t):
    t.transform('one')
    t.end()


@other('splin/a: report: one')
def _(t):
    t.transform('one')
    t.end()


def helper(t):
    t.transform('one')
    path.transform('one')
