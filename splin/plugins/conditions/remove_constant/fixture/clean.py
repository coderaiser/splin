def f():
    if False:
        yield

def h():
    if False:
        x = 1
    return x

if a:
    g()
elif False:
    g()
if x:
    pass
if False:
    g()
elif y:
    h()
if False: g()
if True:
    g()
elif x:
    h()


def k():
    if False:
        def x():
            pass
    return x
