def f():
    if a == b:
        return True
    return False


def g():
    if a:
        return False
    else:
        return True


def h():
    x()
    if a or b:
        return True
    else:
        return False
