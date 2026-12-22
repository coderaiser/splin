def f(a: list, *, b: str):
    c = []
    d = {k: 1 for k in a}
    if len(a) == 0:
        g()
    if len(b) != 0:
        g()
    while len(c) > 0:
        c.pop()
    return len(d) == 0


def g(a: set):
    return not len(a) != 0
