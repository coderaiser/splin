t.not_match(result, re.compile('hello'))
t.not_match(result, re.compile('hello'), 'world')
