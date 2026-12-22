def a(name):
    f = open(name)
    f.close()


def b(name):
    f = open(name)
    g()
    f.close()
    f.name


def c(name):
    f = open(name)
    f.close()
    g()


def d(name):
    f = connect(name)
    g(f)
    f.close()


def e(name):
    f = open(name)
    g(f)


def h(name):
    f = open(name)
    if name:
        f.close()
    f.close()


def i(name):
    f, g = open(name)
    g()
    f.close()


def j(name):
    f = open(name)
    g(f)
    if name:
        pass
