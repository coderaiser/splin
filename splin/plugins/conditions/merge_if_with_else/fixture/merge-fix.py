if a or b:
    g()

if a or b or (lambda: 1):
    g()
else:
    h()
