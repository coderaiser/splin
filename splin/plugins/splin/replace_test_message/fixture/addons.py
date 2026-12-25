@test('a: no report: scan')
def _(t):
    t.transform('scan', {'scan': scan})
    t.end()


@test('a: transform')
def _(t):
    t.no_report_after_transform('dec')
    t.end()


@test('b: transform')
def _(t):
    t.no_report('x', {'x': x})
    t.end()
