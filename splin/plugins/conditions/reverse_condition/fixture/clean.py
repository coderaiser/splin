if not a:
    f()
if a:
    f()
else:
    g()
if not a:
    f()
elif b:
    g()
x = f() if not a else g()
