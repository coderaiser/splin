import functools
from functools import lru_cache


@lru_cache(maxsize=None)
def f():
    pass


@functools.lru_cache(None)
def g():
    pass
