def f():
    if a:
        return True
    return True


def g():
    if a:
        return 1
    return False


def h():
    if a:
        x()
        return True
    return False


def i():
    if a:
        return True
    x()


def j():
    if a:
        return True
    elif b:
        return False


def k():
    if a:
        return True


def l():
    if a:
        x = 1
    return False


def m():
    if a:
        while b:
            pass
    return False
