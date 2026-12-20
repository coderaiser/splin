from splin import operator
from splin._version import read_version
from splin.babel import template
from splin.runner import run

__version__ = read_version('splin')

__all__ = ['__version__', 'operator', 'splin', 'template']


def splin(source, *, fix=True, plugins=(), rules=None, fix_count=4):
    return run(source, plugins, fix=fix, fix_count=fix_count, rules=rules)
