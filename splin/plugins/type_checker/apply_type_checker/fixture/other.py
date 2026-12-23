def constant(a):
    return type_of(a) in KINDS


def unknown(a):
    return type_of(a) in ('Name', 'Wrong')


def negated(a):
    return type_of(a) not in ('Name', 'Call')


def mixed(a):
    return isName(a) or is_ready(a)


def other(a):
    return isName(b) or isCall(a)


def two(a, b):
    return isName(a) or isCall(a)


def long(a):
    x = a
    return isName(x) or isCall(x)


def nothing(a):
    return


def equal(a):
    return kind_of(a) in ('Name', 'Call')


def loose(a):
    return isName(a) or a


def compared(a):
    return a == 'Name'
