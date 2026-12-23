class A:
    def __init__(self, a, /):
        super().__init__(a)


class B:
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
