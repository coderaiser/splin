from types import SimpleNamespace

from tapify import test

from splin import loader


def _rule(**extra):
    return SimpleNamespace(report=lambda: 'm', replace=dict, **extra)


@test('loader: load names a rule with the name of its plugin')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    result = loader.load([plugin])[0].name
    expected = 'p/r'
    t.equal(result, expected)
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


@test('loader: load gives a rule with no config empty options')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    result = loader.load([plugin])[0].options
    expected = {}
    t.deep_equal(result, expected)
    t.end()


@test('loader: load gives a rule the options from its config')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    result = loader.load([plugin], {'p/r': ['on', {'a': 1}]})[0].options
    expected = {'a': 1}
    t.deep_equal(result, expected)
    t.end()


@test('loader: load keeps a rule with the state on')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    result = len(loader.load([plugin], {'p/r': 'on'}))
    t.equal(result, 1)
    t.end()


@test('loader: load keeps a rule with the state True')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    result = len(loader.load([plugin], {'p/r': True}))
    t.equal(result, 1)
    t.end()


@test('loader: load keeps a rule that has only a state in a list')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    result = loader.load([plugin], {'p/r': ['on']})[0].options
    expected = {}
    t.deep_equal(result, expected)
    t.end()


@test('loader: load drops a rule with the state off')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule(), 's': _rule()})
    expected = ['p/s']
    t.deep_equal([rule.name for rule in loader.load([plugin], {'p/r': 'off'})], expected)
    t.end()


@test('loader: load drops a rule with the state False')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    expected = []
    result = loader.load([plugin], {'p/r': False})
    t.deep_equal(result, expected)
    t.end()


@test('loader: load drops a rule with the state off in a list')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    expected = []
    result = loader.load([plugin], {'p/r': ['off', {'a': 1}]})
    t.deep_equal(result, expected)
    t.end()


@test('loader: load drops all rules of a plugin with the state off')
def _(t):
    plugins = [
        SimpleNamespace(name='p', rules={'r': _rule(), 's': _rule()}),
        SimpleNamespace(name='q', rules={'r': _rule()}),
    ]
    expected = ['q/r']
    t.deep_equal([rule.name for rule in loader.load(plugins, {'p': 'off'})], expected)
    t.end()


@test('loader: load lets the config of a rule win over the config of its plugin')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule(), 's': _rule()})
    rules = {'p': 'off', 'p/r': 'on'}
    expected = ['p/r']
    t.deep_equal([rule.name for rule in loader.load([plugin], rules)], expected)
    t.end()


@test('loader: load merges the options of a plugin with the options of its rule')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    rules = {'p': ['on', {'a': 1, 'b': 1}], 'p/r': ['on', {'b': 2}]}
    result = loader.load([plugin], rules)[0].options
    expected = {'a': 1, 'b': 2}
    t.deep_equal(result, expected)
    t.end()


@test('loader: load ignores the config of a rule that no plugin has')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    result = loader.load([plugin], {'q/r': ['on', {'a': 1}]})[0].options
    expected = {}
    t.deep_equal(result, expected)
    t.end()


@test('loader: load gives a rule with no declare a default')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule()})
    t.not_ok(loader.load([plugin])[0].declare)
    t.end()


@test('loader: load keeps the declare of a rule')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': _rule(declare=lambda: {'a': 'import a'})})
    result = loader.load([plugin])[0].declare()
    expected = {'a': 'import a'}
    t.deep_equal(result, expected)
    t.end()


@test('loader: load accepts a Declarator that has no report')
def _(t):
    plugin = SimpleNamespace(name='p', rules={'r': SimpleNamespace(declare=dict)})
    t.not_ok(loader.load([plugin])[0].report)
    t.end()


@test('loader: load gives a rule the library of its plugin')
def _(t):
    plugin = SimpleNamespace(name='p', library='numpy', rules={'r': _rule()})
    result = loader.load([plugin])[0].library
    expected = 'numpy'
    t.equal(result, expected)
    t.end()


@test('loader: load gives no library to a rule that runs anywhere')
def _(t):
    plugin = SimpleNamespace(name='p', library='numpy', anywhere=('r',), rules={'r': _rule()})
    result = loader.load([plugin])[0].library
    expected = ''
    t.equal(result, expected)
    t.end()
