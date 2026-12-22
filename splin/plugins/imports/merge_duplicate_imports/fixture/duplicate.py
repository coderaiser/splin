from a import b
import os
from a import c
from a import b, d


def f():
    from ..x import y
    from ..x import z
