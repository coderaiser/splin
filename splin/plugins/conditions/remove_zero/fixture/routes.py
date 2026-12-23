def f(a, b):
    v0 = {}
    if len(v0) == 0:
        pass
    v1 = [x for x in a]
    if len(v1) == 0:
        pass
    v2 = {1}
    if len(v2) == 0:
        pass
    v3 = {x for x in a}
    if len(v3) == 0:
        pass
    v4 = 'a'
    if len(v4) == 0:
        pass
    v5 = (1, 2)
    if len(v5) == 0:
        pass
    v6 = a.list()
    if len(v6) == 0:
        pass
    v7 = list()
    if len(v7) == 0:
        pass
    v8 = b()
    if len(v8) == 0:
        pass
    v9 = {k: k for k in a}
    if len(v9) == 0:
        pass
    w = a
    if len(w) == 0:
        pass
