super(A, self)


def f(self):
    super(A, self)


class A(B):
    x = super(A, x)

    def f(self):
        super(B, self).f()
        super(A, other).f()
        super().f()

        def g():
            super(A, self).f()

        return [super(A, self) for _ in x]

    def h():
        super(A, self).f()
