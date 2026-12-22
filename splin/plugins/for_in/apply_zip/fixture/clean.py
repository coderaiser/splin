def f(xs, ys):
    for i in range(len(xs)):
        x = xs[i]
        y = ys[i]
        g(i)
    for j in range(len(xs)):
        x = xs[j]
        g(x)
    for k in range(len(xs)):
        x = xs[k]
        y = xs[k]
    for m in range(len(xs)):
        x = ys[m]
        y = zs[m]
    for n in range(3):
        x = xs[n]
        y = ys[n]
    for o in range(len(xs)):
        x = xs[o]


def g(xs, ys):
    for i in range(len(xs)):
        x = xs[i]
        if x:
            pass
    for j in range(len(xs)):
        x = xs[j]
        y = g(j)
    for k in range(len(xs)):
        x = xs[k]
        y = ys[0]
    for m in range(len(xs)):
        x = xs[m]
        y = ys[m]
        g(xs)
