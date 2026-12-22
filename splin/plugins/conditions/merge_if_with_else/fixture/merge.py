if a:
    g()
elif b:
    g()

if a or b:
    g()
elif lambda: 1:
    g()
else:
    h()
