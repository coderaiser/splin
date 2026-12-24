def f(a, b, items):
    for x in items:
        if x != a:
            continue
        c = 1
        g()


def k(a, b):
    if a is not b:
        return
    h()
    g()
