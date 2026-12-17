import importlib
import re

from tapify import test

from splin._sources import ROOT, sources

MODULES = ['babel', 'operator', 'types']


def _unused(module):
    names = importlib.import_module(f'splin.{module}').__all__
    others = [
        path.read_text()
        for path in sources(specs=False) + sources(specs=True)
        if module not in path.relative_to(ROOT).parts[:1]
    ]
    return [n for n in names if not any(re.search(rf'\b{n}\b', text) for text in others)]


@test('used: every export of babel is used outside babel')
def _(t):
    result = _unused('babel')
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test('used: every export of types is used outside types')
def _(t):
    result = _unused('types')
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test('used: every export of the root is used outside the root')
def _(t):
    names = [n for n in vars(importlib.import_module('splin'))['__all__'] if not n.startswith('__')]
    texts = [
        p.read_text()
        for p in sources(specs=True)
        if p.name != '__init__.spec.py' or p.parent != ROOT
    ]
    expected = []
    t.deep_equal([n for n in names if not any(re.search(rf'\b{n}\b', x) for x in texts)], expected)
    t.end()


@test('used: every export of operator is used outside operator')
def _(t):
    result = _unused('operator')
    expected = []
    t.deep_equal(result, expected)
    t.end()
