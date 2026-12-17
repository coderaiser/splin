t.ok(result)
t.ok(re.match('hello', result))
t.ok(PATTERN.search(result, 1))
