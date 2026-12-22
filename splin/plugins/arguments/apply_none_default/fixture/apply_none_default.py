def f(a=[], b: dict = {}):
    """doc"""
    return a, b


class A:
    def g(self, *, c=set()):
        return c


def i(a=[]):
    if a:
        pass
