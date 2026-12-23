def f0(items):
    if a:
        pass
    while i < len(items):
        x = items[i]
        print(x)
        i += 1


def f1(items):
    i = 0; x = 1
    while i < len(items):
        x = items[i]
        print(x)
        i += 1


def f2(items):
    i = foo()
    foo()
    while i < len(items):
        x = items[i]
        print(x)
        i += 1


def f3(items):
    a = i = 0
    while i < len(items):
        x = items[i]
        print(x)
        i += 1


def f4(items):
    a.i = 0
    while i < len(items):
        x = items[i]
        print(x)
        i += 1


def f5(items):
    j = 0
    while i < len(items):
        x = items[i]
        print(x)
        i += 1
