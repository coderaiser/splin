class A(B):
    def f(self):
        super().f()

    @classmethod
    def g(cls):
        return super().g()
