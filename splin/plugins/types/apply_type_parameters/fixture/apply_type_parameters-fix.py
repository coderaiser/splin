from typing import TypeVar


def first[T, K](items: list[T], key: K) -> T:
    return items[0]


def last[T](items: list[T]) -> T:
    return items[-1]
