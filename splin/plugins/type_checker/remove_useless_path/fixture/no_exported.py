__all__ = ['_is']
_is = createTypeChecker(['+: path.a -> +'])
_is(path)
