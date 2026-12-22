def f(xs):
    i = 0
    while i < len(xs):
        x = xs[i]
        if x:
            continue
        i += 1
    j = 0
    while j < len(xs):
        x = xs[j]
        j += 2
    k = 1
    while k < len(xs):
        x = xs[k]
        k += 1
    m = 0
    while m < len(xs):
        x = xs[m]
        m += 1
    g(m)
    while True:
        break
    n = 0
    g()
    while n < len(xs):
        x = xs[n]
        n += 1
    a = 0
    while a < len(xs):
        g(a)
        a += 1
    b = 0
    while b < 3:
        x = xs[b]
        b += 1
    c = 0
    while c < len(xs):
        x = xs[c]
        c -= 1
