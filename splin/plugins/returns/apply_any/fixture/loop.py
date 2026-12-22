def f():
    for x in y:
        if x > 1:
            return True
    return False


def g():
    for x, z in y:
        if x or z:
            return False

    return True
