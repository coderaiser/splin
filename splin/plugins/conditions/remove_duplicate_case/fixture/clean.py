if f():
    b()
elif f():
    c()

if a:
    b()
elif not a:
    c()

match x:
    case 1 if y:
        b()
    case 1:
        c()
