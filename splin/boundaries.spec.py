from tapify import test

import splin as package
from splin import splin
from splin._sources import ROOT, module_of, sources
from splin.plugins import boundaries

ALLOWED = {
    '': {'_version', 'babel', 'operator', 'runner'},
    '__main__': {'worker'},
    'babel': set(),
    'cli': {'', 'babel', 'config', 'exit_codes', 'formatter', 'runner'},
    'config': set(),
    'formatter': set(),
    'formatters': {'formatter'},
    'compare': {'babel'},
    'exit_codes': set(),
    'loader': set(),
    'operator': {'babel', 'compare'},
    'plugins': {'', 'operator', 'types'},
    'runner': {'babel', 'compare', 'traverser', 'loader', 'operator'},
    'test': {'', 'operator'},
    'traverser': set(),
    'types': {'babel'},
    'worker': {'', 'cli', 'exit_codes', 'formatter'},
    '_version': set(),
}

OPTIONS = {
    'package': 'splin',
    'allowed': ALLOWED,
    'external': {'libcst': ['babel']},
    'public': {'babel': ['types']},
}


def _places(path):
    rules = {boundaries.name: ['on', {**OPTIONS, 'layer': module_of(path)}]}
    _, places = splin(path.read_text(), plugins=[boundaries], rules=rules)
    return [f'{path.relative_to(ROOT)}:{place.position.line}: {place.message}' for place in places]


def _problems():
    return [*_places(path) for path in sources(specs=False)]


@test('boundaries: every import follows the table of layers', timeout=30000)
def _(t):
    result = _problems()
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test('boundaries: the root binds no type helper')
def _(t):
    result = sorted(name for name in vars(package) if name.startswith('is_'))
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test('boundaries: no file or directory splin/splin exists')
def _(t):
    t.not_ok((ROOT / 'splin.py').exists() or (ROOT / 'splin').exists())
    t.end()
