class A(B):
    def __init__(self, a):
        super().__init__()


class C(B):
    def __init__(self, a=1):
        super().__init__(a)


class D(B):
    def __init__(self, a: int):
        super().__init__(a)


class E(B):
    @x
    def __init__(self):
        super().__init__()


class F(B):
    def __init__(self):
        super().__init__()
        g()


class G(B):
    def __init__(self):
        g()


class H(B):
    def __init__(self, *a):
        super().__init__(*a)


class I(B):
    def setup(self):
        super().__init__()


class J(B):
    def __init__(self, a, b):
        super().__init__(b, a)


class K:
    def __init__(self):
        super().__init__()


def __init__(self):
    super().__init__()


class L(B):
    def __init__(self):
        if a:
            pass


class M(B):
    def __init__(self):
        super(M, self).__init__()


class N(B):
    def __init__(self, *, a):
        super().__init__(a)
