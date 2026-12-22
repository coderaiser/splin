import inspect
import os
from pathlib import Path

__all__ = ['get_coverage', 'instrument']


_COVERAGE = {}


_CALLER = 2


_OWN_SPECS = str(Path(__file__).with_name('__init__.spec.py'))


def instrument(rules, check, *, env=os.environ, coverage=_COVERAGE, name='SPLIN_INSTRUMENT'):
    covered = set()
    if env.get(name):
        frame = inspect.stack()[_CALLER]
        if frame.filename != _OWN_SPECS:
            coverage[f'{frame.filename}:{frame.lineno}'] = covered, rules

    def checker(path, options=None):
        index, result = check(path, options)
        if index is not None:
            covered.add(index)
        return result

    return checker


def get_coverage():
    return _COVERAGE
