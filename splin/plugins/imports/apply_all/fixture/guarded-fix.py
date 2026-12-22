try:
    from .a import b
except ImportError:
    b = None

if b:
    from . import c


__all__ = [
    'b',
    'c',
]
