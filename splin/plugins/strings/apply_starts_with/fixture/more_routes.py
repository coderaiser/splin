def f():
    a = f'{x}'
    a[:2] == 'ab'


def g():
    b = x()()
    b[:2] == 'ab'
