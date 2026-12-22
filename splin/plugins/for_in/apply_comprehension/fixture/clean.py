r = []
for x in xs:
    r.append(x)


def f(xs, b):
    a = []
    for x in xs:
        a.append(x)
    g(x)
    c = []
    for y in xs:
        c.append(len(c))
    d = [1]
    for y in xs:
        d.append(y)
    e = []
    g()
    for y in xs:
        e.append(y)
    h = []
    for y in xs:
        b.append(y)
    i = []
    for y in xs:
        i.append(y)
    else:
        pass
    j = []
    for y in xs:
        j.append(y)
        g()
    k = []
    for y in xs:
        if y:
            k.append(y)
        else:
            g()
    m = []
    for y in xs:
        m.append((z := y))


def g(xs):
    a = []
    for x in xs:
        a.append(x, x)
    b = []
    for x in xs:
        b.extend(x)
    if xs:
        pass
    for x in xs:
        b.append(x)
