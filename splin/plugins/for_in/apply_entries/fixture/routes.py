def f():
    d = {k: k for k in x}
    for k in d:
        v = d[k]
        g(v)


def h():
    d = x.dict()
    for k in d:
        v = d[k]
        g(v)


def i():
    d = list()
    for k in d:
        v = d[k]
        g(v)


def j():
    d = x
    for k in d:
        v = d[k]
        g(v)
