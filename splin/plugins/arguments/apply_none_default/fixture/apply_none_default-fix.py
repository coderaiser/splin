def f(a=None, b: dict | None = None):
    """doc"""
    if a is None:
        a = []
    if b is None:
        b = {}
    return a, b


class A:
    def g(self, *, c=None):
        if c is None:
            c = set()
        return c


def i(a=None):
    if a is None:
        a = []
    if a:
        pass
