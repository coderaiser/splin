def f():
    for x in y:
        if x:
            return True
    else:
        g()
    return False


def g():
    for x in y:
        if await x:
            return True
    return False


async def h():
    async for x in y:
        if x:
            return True
    return False


def i():
    for x in y:
        h()
        if x:
            return True
    return False


def j():
    for x in y:
        if x:
            return x
    return False


def k():
    for x in y:
        if (z := x):
            return True
    return False


def l():
    for x in y:
        if x:
            z = 1
    return False


def m():
    for x in y:
        if x:
            h()
            return True
    return False


def n():
    for x in y:
        h()
    return False


def o():
    for x in y:
        if x:
            while x:
                pass
    return False
