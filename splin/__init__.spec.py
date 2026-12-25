import importlib
from types import SimpleNamespace

from tapify import test

from splin import splin
from splin.plugins import tapify as tapify_plugin

SOURCE = 't.equal(expected, a)\nt.equal(expected, f(1))\n'


@test('splin: check mode returns the input source')
def _(t):
    result = splin(SOURCE, fix=False, plugins=[tapify_plugin])[0]
    t.equal(result, SOURCE)
    t.end()


@test('splin: check mode returns places')
def _(t):
    result = len(splin(SOURCE, fix=False, plugins=[tapify_plugin])[1])
    t.equal(result, 2)
    t.end()


NO_EXTRACT = {'tapify/extract-result-from-assertion': ['off']}


@test('splin: with no plugin there is no place')
def _(t):
    expected = []
    result = splin(SOURCE, fix=False)[1]
    t.deep_equal(result, expected)
    t.end()


@test('splin: fix mode changes the code')
def _(t):
    result = splin(SOURCE, fix=True, plugins=[tapify_plugin], rules=NO_EXTRACT)[0]
    expected = 't.equal(a, expected)\nt.equal(f(1), expected)\n'
    t.equal(
        result,
        expected,
    )
    t.end()


@test('splin: fix_count 4 is the same as the default')
def _(t):
    code = 't.equal(expected, t.equal(expected, a))\n'
    result = splin(code, fix=True, plugins=[tapify_plugin], rules=NO_EXTRACT, fix_count=4)
    t.deep_equal(
        result,
        splin(code, fix=True, plugins=[tapify_plugin], rules=NO_EXTRACT),
    )
    t.end()


@test('splin: the default makes more than one pass')
def _(t):
    code = 't.equal(expected, t.equal(expected, a))\n'
    result = splin(code, fix=True, plugins=[tapify_plugin], rules=NO_EXTRACT)[0]
    expected = 't.equal(t.equal(a, expected), expected)\n'
    t.equal(
        result,
        expected,
    )
    t.end()


@test('splin: fix_count 2 makes two passes')
def _(t):
    code = 't.equal(expected, t.equal(expected, a))\n'
    result = splin(code, fix=True, plugins=[tapify_plugin], rules=NO_EXTRACT, fix_count=2)[0]
    expected = 't.equal(t.equal(a, expected), expected)\n'
    t.equal(
        result,
        expected,
    )
    t.end()


@test('splin: the old name lint does not exist')
def _(t):
    t.not_ok(hasattr(importlib.import_module('splin'), 'lint'))
    t.end()


@test('splin: the root has no type helper')
def _(t):
    t.not_ok(hasattr(importlib.import_module('splin'), 'isName'))
    t.end()


@test('splin: the root exports operator and template')
def _(t):
    root = importlib.import_module('splin')
    t.ok(hasattr(root, 'operator') and hasattr(root, 'template'))
    t.end()


def _word_plugin():
    def report(options):
        return options['word']

    rule = SimpleNamespace(report=report, traverse=lambda *, push: {'Name': push})
    return SimpleNamespace(name='p', rules={'r': rule})


@test('splin: rules give options to a rule')
def _(t):
    rules = {'p/r': ['on', {'word': 'bad'}]}
    _, places = splin('a\n', fix=False, plugins=[_word_plugin()], rules=rules)
    expected = ['bad']
    t.deep_equal([place.message for place in places], expected)
    t.end()


@test('splin: rules turn a rule off')
def _(t):
    _, places = splin('a\n', fix=False, plugins=[_word_plugin()], rules={'p/r': 'off'})
    expected = []
    t.deep_equal(places, expected)
    t.end()


def _replaced(to, source):
    rule = SimpleNamespace(report=lambda: 'm', replace=lambda: {'f(__a)': to})
    return splin(source, plugins=[SimpleNamespace(name='p', rules={'r': rule})])[0]


@test('template: a quoted placeholder takes a string as it is')
def _(t):
    result = _replaced('g("__a")', 'f("hi")\n')
    expected = 'g("hi")\n'
    t.equal(result, expected)
    t.end()


@test('template: a quoted placeholder keeps the quotes around a name')
def _(t):
    result = _replaced("g('__a')", 'f(x)\n')
    expected = "g('x')\n"
    t.equal(result, expected)
    t.end()


@test('template: a quoted word that is no variable stays')
def _(t):
    result = _replaced('g("__main__", __a)', 'f(x)\n')
    expected = 'g("__main__", x)\n'
    t.equal(result, expected)
    t.end()
