from tapify import test

from splin import traverser


@test('traverser: merge calls the visitors of one name in order')
def _(t):
    calls = []
    merged = traverser.merge(
        [{'Call': lambda p: calls.append(1)}, {'Call': lambda p: calls.append(2)}]
    )
    merged['Call'](None)
    expected = [1, 2]
    t.deep_equal(calls, expected)
    t.end()


@test('traverser: merge keeps the names apart')
def _(t):
    merged = traverser.merge([{'Call': print}, {'Name': print}])
    result = sorted(merged)
    expected = ['Call', 'Name']
    t.deep_equal(result, expected)
    t.end()
