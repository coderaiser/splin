x = 1
y = x


def read_twice():
    a = g()
    b = a
    return a


def changed():
    a = 1
    a += 1
    return a


def not_adjacent():
    a = g()
    h()
    return a


def annotated():
    a: int = 1
    return a


def tuple_target():
    a, b = c
    return a


def chained():
    a = b = 1
    return a


def attribute():
    self.a = 1
    return a


def dynamic():
    a = 1
    b = a
    return locals()


def closure():
    a = 1
    b = a
    return lambda: a


def one_line():
    a = 1; return a


def from_outer():
    g()
    return x


def parameter(a):
    g()
    return a


class C:
    a = 1
    b = a


def bare():
    return
