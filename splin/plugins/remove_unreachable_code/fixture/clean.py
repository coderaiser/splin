def f():
    return 1
    yield


def g():
    raise E
    global x


def h():
    use(x)
    return
    x = 1


def i():
    if x:
        return
    g()
