class A(B):
    def f(self):
        super(A, self).f()

    @classmethod
    def g(cls):
        return super(A, cls).g()
