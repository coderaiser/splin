def a(x):
    y = x
    return y


def b(z):
    y = z
    return y


@deco
def c(x):
    y = x
    return y


async def d(x):
    y = x
    return y


def e():
    pass


def f():
    pass


def g(n):
    m = n
    return g(m)


def h(n):
    m = n
    return g(m)


class A:
    def i(self):
        y = 1
        return y

    def j(self):
        y = 1
        return y
