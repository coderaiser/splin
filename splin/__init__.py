from splin import operator
from splin.babel import template
from splin.runner import run

__version__ = "0.1.2"

__all__ = ["__version__", "operator", "splin", "template"]


def splin(source, *, fix=False, plugins=(), fix_count=4):
    return run(source, plugins, fix=fix, fix_count=fix_count)
