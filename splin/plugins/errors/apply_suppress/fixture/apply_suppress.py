"""doc"""

from __future__ import annotations

try:
    a()
except OSError:
    pass


def f():
    try:
        b()
        c()
    except (KeyError, ValueError):
        pass
