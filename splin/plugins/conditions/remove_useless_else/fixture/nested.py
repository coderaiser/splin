def f(a, s):
    if a:
        return 1
    else:
        if s:
            return 2
        else:
            raise TypeError()
