def f(y):
    return all(not x > 1 for x in y)


def g():
    return all(not (x or z) for x, z in y)
