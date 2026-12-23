class A(Base):
    def __init__(self, a, /):
        super().__init__(a)


class B(Base):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
