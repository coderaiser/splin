def f(a):
    g(a)
    return a.c


def h(a, x):
    g(a, a.c, x.a, x.b, a=1)
