from tapify import stub
from tapify import test
@test('a: b')
def _(t):
    fn = stub()
    fn()
    t.end()
