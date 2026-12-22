def f(xs):
    for i, x in enumerate(xs):
        g(i, x)


def h(xs):
    for i, x in enumerate(xs):
        pass
    g(i)
