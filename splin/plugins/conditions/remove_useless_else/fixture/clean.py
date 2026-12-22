if a:
    b()
else:
    c()


def f():
    if a:
        return 1
    elif b:
        return 2
    else:
        c()

    if a:
        return

    if a:
        b()
    elif c:
        return
    else:
        d()


def g():
    if a: return
    else:
        b()
