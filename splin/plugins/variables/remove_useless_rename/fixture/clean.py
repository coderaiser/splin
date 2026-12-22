b = a
g(b, b)
def f(a, c, d):
    b = a
    a = 1
    g(b, b)
    e = c
    e += 1
    g(e, e)
    h = d
    return h
def i(a):
    _b = a
    g(_b, _b)
    j = k
    g(j, j)
    a.x = a
    g(a.x, a.x)
def l(a):
    global m
    m = a
    g(m, m)
def n(a):
    b = a
    g(b, b, locals())
def o(a):
    b = a; g(b, b)
def p(url, new_scheme):
    scheme, auth = url
    if scheme is None:
        scheme = new_scheme
    return scheme, scheme
def q(a, c):
    b, d = c
    b = a
    g(b, b)
def r(a):
    if c:
        b = a
    g(b, b)
def s(a, c):
    a, d = c
    b = a
    g(b, b)
