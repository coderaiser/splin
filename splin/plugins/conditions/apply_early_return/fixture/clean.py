def f(a):
    if a:
        x()
    else:
        y()
    z()


def g(a):
    if a:
        return 1
    else:
        y()


def h(a):
    if a:
        x()
    else:  # why
        y()


def i(a):
    if a:
        if a > 1:
            return 1
    else:
        y()


if a:
    x()
else:
    y()
