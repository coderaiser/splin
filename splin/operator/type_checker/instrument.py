import inspect
import os

__all__ = ['get_coverage', 'instrument']


_COVERAGE = {}


_CALLER = 2


def instrument(rules, check, *, env=os.environ, coverage=_COVERAGE, name='SPLIN_INSTRUMENT'):
    covered = set()
    if env.get(name):
        frame = inspect.stack()[_CALLER]
        location = f'{frame.filename}:{frame.lineno}'
        coverage[location] = covered, rules

    def checker(path, options=None):
        index, result = check(path, options)
        if index is not None:
            covered.add(index)
        return result

    return checker


def get_coverage():
    return _COVERAGE
