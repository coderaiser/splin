def f(xs):
    for i in range(len(xs)):
        x = xs[i]
        g(i, x)


def h(xs):
    for i in range(len(xs)):
        x = xs[i]
    g(i)
