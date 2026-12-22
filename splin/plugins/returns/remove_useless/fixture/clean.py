def f(a):
    if a:
        return 1
    return None
def g():
    return
def h():
    return 1
def i():
    g()
    return 1
def j(a):
    if a:
        return
    g()
