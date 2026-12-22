def f(y):
    for x in y:
        if x > 1:
            return False
    return True


def g():
    for x, z in y:
        if x or z:
            return False

    return True
