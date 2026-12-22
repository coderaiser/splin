from typing import TypeVar

A = TypeVar('A', bound=int)
B = TypeVar('X')
C = TypeVar('C')
D = TypeVar('D')
E = TypeVar('E')
G: int = TypeVar('G')
H = I = TypeVar('H')
J = other('J')


class K:
    def f(self, c: C) -> C:
        pass


def g(d: D) -> D:
    pass


items: list[D] = []


def h(a: A, b: B, g: G, i: H, j: J):
    pass


__all__ = ['E']


def i(e: E):
    pass


F = TypeVar('F'); x = 1


def j(f: F):
    pass
