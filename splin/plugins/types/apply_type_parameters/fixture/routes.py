from typing import TypeVar

m.T = TypeVar('T')
U = a.TypeVar('U')


def f(x: U) -> T:
    return x
