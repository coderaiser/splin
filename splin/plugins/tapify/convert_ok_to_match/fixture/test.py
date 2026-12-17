t.ok(re.search('^Cannot read config file', message))
t.ok(re.search('^ENOENT: no such file or directory', body), 'should return error')
