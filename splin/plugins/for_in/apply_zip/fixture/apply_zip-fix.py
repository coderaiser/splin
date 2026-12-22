def f(xs, ys):
    for x, y in zip(xs, ys, strict=True):
        g(x, y)


def two(xs, ys):
    for x, y in zip(xs, ys, strict=True):
        pass
