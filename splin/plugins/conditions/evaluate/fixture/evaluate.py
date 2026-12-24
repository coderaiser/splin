def f():
    a = True
    b = False
    if a:
        g()
    if b:
        g()
    else:
        h()
    if b:
        g()
