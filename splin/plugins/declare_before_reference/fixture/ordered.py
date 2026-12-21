from __future__ import annotations

import os
from a import b

print(__name__, os, b)


def print():
    pass


def f(x: Later) -> Later:
    return helper(x)


def helper(x):
    x = x + 1
    return [y for y in x]


y = 1


class Later:
    pass


from Later import thing

g = lambda: z
z = 1


def outer():
    global w
    use(w)
    w = 1


try:
    unicode
except NameError:
    unicode = str

for i in b:
    if i > 1:
        use(last)
    last = i

if b:
    pass


def one_line(): return 1


def stored_before():
    if b:
        r = 1
    use(r)
    r = 2


def stored_in_tuple():
    with b as (p, *q):
        use(p, q)
    p = 1
    q = 2


def stored_by_for():
    for [m, n] in b:
        use(m, n)
    m = 1


def unpacked():
    k, v = b
    use(k)
    k = 1


def walrus():
    if (w := b):
        use(w)
    w = 1
