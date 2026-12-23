def f(x):
    d = {}
    a = d.get(1.5, 2)
    e = {k: k for k in x}
    b = e.get('a', 2)
    g = x.dict()
    c = g['a'] if 'a' in g else 2
    h = list()
    i = h['a'] if 'a' in h else 2
    j = dict()
    k = j.get('a', 2)
