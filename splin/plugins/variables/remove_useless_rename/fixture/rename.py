def f(a):
    b = a
    g(b)
    return b.c


def h(a, x):
    b = a
    g(b, b.c, x.a, x.b, a=1)
