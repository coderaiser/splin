def f(s: str):
    a = s.startswith('ab')
    b = s.endswith('cd')
    t = s.lower()
    return not t.startswith('x')


def g(x):
    s = str(x)
    return s.startswith('a')
