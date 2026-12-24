A = True
if A:
    f()


def f(c):
    a = True
    a = c
    if a:
        g()
    b = 1
    if b:
        g()
    if c:
        g()
    if d:
        g()

B = False


def g():
    if B:
        h()
