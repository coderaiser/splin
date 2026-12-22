def f(s: str):
    a = s[:2] == 'ab'
    b = s[-2:] == 'cd'
    t = s.lower()
    return t[:1] != 'x'


def g(x):
    s = str(x)
    return s[:1] == 'a'
