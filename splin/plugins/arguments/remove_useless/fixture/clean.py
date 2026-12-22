def f(a):
    pass
f(x)
f(x, g())
f(x, y=1)
f(*x, y)
def h(*a):
    pass
h(1, 2)
@dec
def i(a):
    pass
i(1, 2)
def j(a):
    pass
j = k
j(1, 2)
def m(a):
    pass
def m(a, b):
    pass
m(1, 2, 3)
obj.f(1, 2)
unknown(1, 2)
def n(a):
    pass
def o(n):
    n(1, 2)
def p(a):
    pass
p, q = r
p(1, 2)
