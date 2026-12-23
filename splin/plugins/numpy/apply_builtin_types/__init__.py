from splin.plugins._library import builtin_aliases

NAMES = ('complex', 'float', 'int', 'object', 'str')
TABLE = {f'numpy.{name}': name for name in NAMES}


def report():
    return 'Use builtin types instead of removed NumPy aliases'


include, filter, fix = builtin_aliases(TABLE)
