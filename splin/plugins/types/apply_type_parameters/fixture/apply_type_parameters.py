from typing import TypeVar

T = TypeVar('T')
K = TypeVar('K')


def first(items: list[T], key: K) -> T:
    return items[0]


def last(items: list[T]) -> T:
    return items[-1]
