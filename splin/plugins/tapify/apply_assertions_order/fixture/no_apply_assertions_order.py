def f(t):
    cleanup()
    t.equal(1, 1)
    t.end()


def g(t):
    t.end()


def h(t):
    cleanup()
    other()
    t.end()


def i(t):
    x = 1
    t.end()
