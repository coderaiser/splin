def f(d: dict, k):
    e = {'a': 1}
    x = d.get(k, None)
    y = e.get('a', x)
