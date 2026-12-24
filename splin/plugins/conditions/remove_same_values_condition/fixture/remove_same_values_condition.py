def f(a, b, items):
    for x in items:
        if x != a:
            continue
        c = 1
        if x == a:
            g()


def k(a, b):
    if a is not b:
        return
    h()
    if a is b:
        g()
