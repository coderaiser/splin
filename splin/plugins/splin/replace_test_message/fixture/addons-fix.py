@test('a: transform: scan')
def _(t):
    t.transform('scan', {'scan': scan})
    t.end()


@test('a: no report after transform')
def _(t):
    t.no_report_after_transform('dec')
    t.end()


@test('b: no report')
def _(t):
    t.no_report('x', {'x': x})
    t.end()
