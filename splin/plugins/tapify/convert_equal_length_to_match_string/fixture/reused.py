@test('x')
def _(t):
    count = len(re.findall('a', text))
    t.equal(count, 1)
    print(count)
    t.end()
