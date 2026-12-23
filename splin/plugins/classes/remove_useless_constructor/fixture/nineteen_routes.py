class A(B):
    def __init__(self, a, /):
        super().__init__(a)


class C(B):
    def __init__(self, **options):
        super().__init__()
