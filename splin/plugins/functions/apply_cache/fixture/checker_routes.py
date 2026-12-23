from functools import lru_cache


@lru_cache()
def a():
    pass


@lru_cache(typed=None)
def b():
    pass
