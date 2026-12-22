def f(xs):
    for i in range(len(xs)):
        x = xs[i]
        g(i)
    for j in range(len(xs)):
        y = xs[j]
        xs.append(y)
    for k in range(len(xs)):
        g(xs[k])
    for m in range(len(xs)):
        z = xs[m]
    g(m)
    for n in range(3):
        g(n)
    for a in xs:
        g(a)
    for b in range(len(xs)):
        xs[b] = 0
    for c in range(len(xs)):
        e = ys[c]
    for h in range(1, len(xs)):
        e = xs[h]
    for q, r in range(len(xs)):
        e = xs[q]
    for s in range(len(g())):
        e = xs[s]
    for t in range(len(xs)): e = xs[t]
    for u in range(len(xs)):
        e = xs[1:]
