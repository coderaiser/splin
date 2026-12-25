now = datetime.now()
t.equal(now, other)
day = date(2000, 1, 1)
t.equal(result, day)
expected = bytes('a', 'utf8')
t.equal(result, expected)
items = [1]
t.equal(result, items)
