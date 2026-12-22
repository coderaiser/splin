"""doc"""

from __future__ import annotations
from contextlib import suppress

with suppress(OSError):
    a()


def f():
    with suppress(KeyError, ValueError):
        b()
        c()
