def f(a: list, *, b: str):
    c = []
    d = {k: 1 for k in a}
    if not a:
        g()
    if b:
        g()
    while c:
        c.pop()
    return not d


def g(a: set):
    return not a
