def f(d: dict, k):
    e = {'a': 1}
    x = d[k] if k in d else None
    y = e['a'] if 'a' in e else x
