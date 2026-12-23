def f(a, b):
    v0 = {}
    if not v0:
        pass
    v1 = [x for x in a]
    if not v1:
        pass
    v2 = {1}
    if not v2:
        pass
    v3 = {x for x in a}
    if not v3:
        pass
    v4 = 'a'
    if not v4:
        pass
    v5 = (1, 2)
    if not v5:
        pass
    v6 = a.list()
    if len(v6) == 0:
        pass
    v7 = list()
    if not v7:
        pass
    v8 = b()
    if len(v8) == 0:
        pass
    v9 = {k: k for k in a}
    if not v9:
        pass
    w = a
    if len(w) == 0:
        pass
