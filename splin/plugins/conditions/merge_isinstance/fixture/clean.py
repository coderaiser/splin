a = isinstance(x, int) or isinstance(y, str)
b = isinstance(x, TYPES) or isinstance(x, str)
c = isinstance(x, int) and isinstance(x, str)
d = isinstance(x, int) or x
e = isinstance(f(), int) or isinstance(f(), str)
g = isinstance(x, (int, str)) or isinstance(x, bytes)
h = isinstance(x, int) or issubclass(x, str)
i = isinstance(x, int, extra) or isinstance(x, str)
