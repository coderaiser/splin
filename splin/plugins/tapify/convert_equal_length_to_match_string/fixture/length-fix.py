@test('x')
def _(t):
    t.match(text, re.compile('a+'))
    t.end()
