try:
    import a
except ImportError:
    import io as a

try:
    from b import c
except ImportError:
    c = None
else:
    import d
finally:
    import e

try:
    if f:
        import g
except* ImportError:
    pass
