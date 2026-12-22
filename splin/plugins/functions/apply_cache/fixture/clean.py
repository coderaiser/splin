from functools import lru_cache


@lru_cache(maxsize=10)
def f():
    pass


@lru_cache
def g():
    pass


@other(None)
def h():
    pass
