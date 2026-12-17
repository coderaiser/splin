@test('a: b')
def _(t):
    connect('/', {'prefix': 'hello'}, lambda socket, callback: t.end())
