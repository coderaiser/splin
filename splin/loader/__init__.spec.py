from types import SimpleNamespace

from tapify import test

from splin import loader


def _rule(**extra):
    return SimpleNamespace(report=lambda: 'm', replace=dict, **extra)


@test('loader: load names a rule with the name of its plugin')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    t.equal(loader.load([plugin])[0].name, 'p/r')
    t.end()


@test('loader: load gives a rule with no guards a default')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    result = loader.load([plugin])[0].match()
    expected = {}
    t.deep_equal(result, expected)
    t.end()


@test('loader: load keeps the guards of a rule')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule(match=lambda: {'a': 1})})
    result = loader.load([plugin])[0].match()
    expected = {'a': 1}
    t.deep_equal(result, expected)
    t.end()


@test('loader: load gives all rules of all plugins')
def _(t):
    plugins = [
        SimpleNamespace(name='p', rules={'r': _rule(), 's': _rule()}),
        SimpleNamespace(name='q', rules={'r': _rule()}),
    ]
    expected = ['p/r', 'p/s', 'q/r']
    t.deep_equal([rule.name for rule in loader.load(plugins)], expected)
    t.end()


@test('loader: load gives a rule with no include and no filter a default')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    rule = loader.load([plugin])[0]
    expected = [None, None]
    t.deep_equal([rule.include, rule.filter], expected)
    t.end()


@test('loader: load keeps the include and the filter of a rule')
def _(t):
    plugin = SimpleNamespace(
        name='p',
        rules={'r': _rule(include=lambda: ['Call'], filter=lambda path: True)},
    )
    rule = loader.load([plugin])[0]
    expected = [['Call'], True]
    t.deep_equal([rule.include(), rule.filter(None)], expected)
    t.end()


@test('loader: load gives a rule with no exclude a default')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    t.not_ok(loader.load([plugin])[0].exclude)
    t.end()


@test('loader: load keeps the exclude of a rule')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule(exclude=lambda: ['f(__a)'])})
    result = loader.load([plugin])[0].exclude()
    expected = ['f(__a)']
    t.deep_equal(result, expected)
    t.end()
