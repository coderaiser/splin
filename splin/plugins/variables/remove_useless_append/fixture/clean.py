def f(x):
    a = []
    a.append(x())
    b = x
    b.append(1)
    c = []
    c.append(1)
    c.pop()
    d = []
    y = d.append(1)
    return y


a = []
a.append(1)


def g(x):
    keep = []
    keep.append(x)
