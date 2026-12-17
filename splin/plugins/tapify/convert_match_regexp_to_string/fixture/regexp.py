t.match(result, re.compile('hello'))
t.match(result, re.compile('hello'), 'world')
t.match(result, re.compile(r'hello'))
t.match(result, re.compile("hello world"), 'world')
