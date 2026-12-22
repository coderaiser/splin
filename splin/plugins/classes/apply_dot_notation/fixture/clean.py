a = getattr(x, 'name', None)
b = getattr(x, name)
c = getattr(x, 'a b')
d = getattr(x, '__secret')
e = getattr(x, 'class')
f = getattr(x + y, 'z')


def getattr(a, b):
    pass


g = getattr(x, 'name')
