class A(B):
    def __init__(self, a, b):
        super().__init__(a, b)


class C(B):
    x = 1

    def __init__(self):
        super().__init__()
