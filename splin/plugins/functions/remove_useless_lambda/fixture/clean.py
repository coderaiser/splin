a = lambda x: f(x)
b = lambda x: str(y)
c = lambda x, y: str(x)
d = lambda: str()
e = lambda x: x.strip()
g = lambda x=1: str(x)
h = lambda x: str(x, 'a')
i = lambda x: str(*x)


class A:
    key = lambda self: len(self)


def j(str):
    return lambda x: str(x)
