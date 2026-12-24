def f(a, b):
    if a != b:
        return
    a = 1
    if a == b:
        g()


def k(a, b):
    if a != b:
        return
    h()
    if a == b:
        g()


def m(a, b):
    if a != b:
        g()
    if a == b:
        g()


def n(a, b):
    if a != b:
        return
    if a == b:
        g()
    else:
        h()


def o(a):
    if a.x != 1:
        return
    if a.x == 1:
        g()


if x != y:
    raise SystemExit
if x == y:
    g()


def p(a, b):
    if a == b:
        return
    elif a != b:
        g()


def q(a, b):
    if a is not b:
        return
    for a in x:
        pass
    if a is b:
        g()


def r(a, b):
    if a.x != b:
        return
    if a.x == b:
        g()


def s(a, b):
    for x in a:
        if a != b:
            x += 1
        if a == b:
            g()


def t(a, b):
    if a != b:
        g()
    elif a == b:
        g()


def u(a, b):
    if a != b:
        return
    if a == b.c:
        g()


def v(a, b):
    while x:
        if a != b:
            continue
        else:
            h()
        if a == b:
            g()


def w(a, b):
    if a != b: return
    if a == b: g()


def y(a, b):
    if a != b:
        h()
    if a == b:
        g()


def z(a, b, c):
    if a < b < c:
        g()
    if c != b:
        return
    if a == b:
        g()
