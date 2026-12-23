def f(x):
    d = {}
    a = d[1.5] if 1.5 in d else 2
    e = {k: k for k in x}
    b = e['a'] if 'a' in e else 2
    g = x.dict()
    c = g['a'] if 'a' in g else 2
    h = list()
    i = h['a'] if 'a' in h else 2
    j = dict()
    k = j['a'] if 'a' in j else 2
