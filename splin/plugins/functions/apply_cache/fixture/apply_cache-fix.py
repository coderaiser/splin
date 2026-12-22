import functools
from functools import lru_cache, cache


@cache
def f():
    pass


@functools.cache
def g():
    pass
