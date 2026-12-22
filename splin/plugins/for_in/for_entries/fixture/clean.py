def f(xs):
    for i in range(len(xs)):
        x = xs[i]
        g(x)
    for j in range(len(xs)):
        y = xs[j]
        j += 1
    for k in range(len(xs)):
        z = xs[k]
        k = g(k)
    for u in range(len(xs)):
        e = ys[u]
        g(u)
    for v in range(len(xs)):
        e = xs[v]
        v, w = g()
