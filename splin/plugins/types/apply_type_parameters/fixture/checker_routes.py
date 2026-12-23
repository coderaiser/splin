from typing import TypeVar

if x: T = TypeVar('T')


def f(a: T) -> T:
    return a
