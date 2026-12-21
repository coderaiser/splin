@test('rule: transform: xxx')
def _(t):
    t.transform_with_options('xxx', {'a': 'b'})
    t.end()
