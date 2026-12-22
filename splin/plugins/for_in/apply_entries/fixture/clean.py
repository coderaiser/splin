def f(d, e: dict):
    for k in d:
        v = d[k]
        g(k, v)
    for k in e:
        v = e[k]
    for k in e:
        e[k] = 1
        g(k)
    for k in e:
        v = e[k]
        e[k] = v + 1
    for k in e:
        v = f[k]
        g(k, v)
    for k in e:
        a.v = e[k]
        g(k)
