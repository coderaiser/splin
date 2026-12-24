from types import SimpleNamespace

from tapify import test

from splin import runner, splin, template


def _rule(match=None, **extra):
    return SimpleNamespace(
        report=lambda: 'use g',
        replace=lambda: {'f(__a)': 'g(__a)'},
        **({'match': match} if match else {}),
    )


def _plugin(**kwargs):
    return SimpleNamespace(name='p', rules={'r': _rule(**kwargs)})


@test('runner: run in check mode returns the source')
def _(t):
    result = runner.run('f(1)\n', [_plugin()], fix=False, fix_count=1)[0]
    expected = 'f(1)\n'
    t.equal(result, expected)
    t.end()


@test('runner: run in check mode returns a place')
def _(t):
    _, places = runner.run('x = 1\nf(1)\n', [_plugin()], fix=False, fix_count=1)
    expected = [runner.Place('p/r', 'use g', runner.Position(2, 0))]
    t.deep_equal(
        places,
        expected,
    )
    t.end()


@test('runner: run in fix mode returns the fixed source')
def _(t):
    result = runner.run('f(1)  # c\n', [_plugin()], fix=True, fix_count=1)[0]
    expected = 'g(1)  # c\n'
    t.equal(result, expected)
    t.end()


@test('runner: run in fix mode returns no place after the fix')
def _(t):
    expected = []
    result = runner.run('f(1)\n', [_plugin()], fix=True, fix_count=1)[1]
    t.deep_equal(result, expected)
    t.end()


@test('runner: run with a guard that says no does not report')
def _(t):
    plugin = _plugin(match=lambda: {'f(__a)': lambda variables, path: False})
    expected = []
    result = runner.run('f(1)\n', [plugin], fix=False, fix_count=1)[1]
    t.deep_equal(result, expected)
    t.end()


@test('runner: run with a guard that says yes reports')
def _(t):
    plugin = _plugin(match=lambda: {'f(__a)': lambda variables, path: True})
    result = len(runner.run('f(1)\n', [plugin], fix=False, fix_count=1)[1])
    t.equal(result, 1)
    t.end()


@test('runner: one pass fixes one level')
def _(t):
    result = runner.run('f(f(1))\n', [_plugin()], fix=True, fix_count=1)[0]
    expected = 'g(f(1))\n'
    t.equal(result, expected)
    t.end()


@test('runner: more passes fix the next level')
def _(t):
    result = runner.run('f(f(1))\n', [_plugin()], fix=True, fix_count=2)[0]
    expected = 'g(g(1))\n'
    t.equal(result, expected)
    t.end()


@test('runner: passes stop when nothing changes')
def _(t):
    result = runner.run('x = 1\n', [_plugin()], fix=True, fix_count=9)[0]
    expected = 'x = 1\n'
    t.equal(result, expected)
    t.end()


def _includer(**extra):
    return SimpleNamespace(
        name='p',
        rules={
            'r': SimpleNamespace(
                report=lambda: 'use g',
                include=lambda: ['Call'],
                fix=lambda path: setattr(path.node.func, 'value', 'g'),
                **extra,
            )
        },
    )


def _second_call(path):
    return path.node.args[0].value.value == '2'


@test('runner: an Includer reports each node of its include list')
def _(t):
    _, places = runner.run('f(1)\nf(2)\n', [_includer()], fix=False, fix_count=1)
    expected = [1, 2]
    t.deep_equal([place.position.line for place in places], expected)
    t.end()


@test('runner: an Includer includes the nodes that match a template')
def _(t):
    plugin = _includer()
    plugin.rules['r'].include = lambda: ['f(__a)']
    _, places = runner.run('f(1)\ng(2)\n', [plugin], fix=False, fix_count=1)
    expected = [1]
    t.deep_equal([place.position.line for place in places], expected)
    t.end()


@test('runner: an Includer does not report the nodes that match an exclude template')
def _(t):
    plugin = _includer(exclude=lambda: ['f(2)'])
    _, places = runner.run('f(1)\nf(2)\n', [plugin], fix=False, fix_count=1)
    expected = [1]
    t.deep_equal([place.position.line for place in places], expected)
    t.end()


@test('runner: an Includer does not report the nodes that match an exclude node name')
def _(t):
    plugin = _includer(exclude=lambda: ['Call'])
    expected = []
    result = runner.run('f(1)\n', [plugin], fix=False, fix_count=1)[1]
    t.deep_equal(result, expected)
    t.end()


@test('runner: an Includer keeps the nodes that match no exclude template')
def _(t):
    plugin = _includer(exclude=lambda: ['g(__a)'])
    _, places = runner.run('f(1)\n', [plugin], fix=False, fix_count=1)
    result = len(places)
    t.equal(result, 1)
    t.end()


@test('runner: an Includer does not fix the nodes that match an exclude template')
def _(t):
    plugin = _includer(exclude=lambda: ['f(__a)'])
    result = runner.run('f(1)\n', [plugin], fix=True, fix_count=1)[0]
    expected = 'f(1)\n'
    t.equal(result, expected)
    t.end()


@test('runner: an Includer with a filter that says no does not report')
def _(t):
    plugin = _includer(filter=lambda path: False)
    expected = []
    result = runner.run('f(1)\n', [plugin], fix=False, fix_count=1)[1]
    t.deep_equal(result, expected)
    t.end()


@test('runner: an Includer reports only the nodes its filter accepts')
def _(t):
    plugin = _includer(filter=_second_call)
    _, places = runner.run('f(1)\nf(2)\n', [plugin], fix=False, fix_count=1)
    expected = [2]
    t.deep_equal([place.position.line for place in places], expected)
    t.end()


@test('runner: an Includer in check mode does not call fix')
def _(t):
    result = runner.run('f(1)\n', [_includer()], fix=False, fix_count=1)[0]
    expected = 'f(1)\n'
    t.equal(result, expected)
    t.end()


@test('runner: an Includer in fix mode calls fix')
def _(t):
    result = runner.run('f(1)  # c\n', [_includer()], fix=True, fix_count=1)[0]
    expected = 'g(1)  # c\n'
    t.equal(result, expected)
    t.end()


def _rename(variables, path):
    path.node.func.value = 'g'


def _build(variables, path):
    return template('h(1)')


@test('runner: run calls a replacement function with the values and the path')
def _(t):
    plugin = _plugin_of(replace=lambda: {'f(__a)': _rename})
    result = runner.run('f(1)  # c\n', [plugin], fix=True, fix_count=1)[0]
    expected = 'g(1)  # c\n'
    t.equal(result, expected)
    t.end()


@test('runner: run replaces the node with the node a replacement function gives')
def _(t):
    plugin = _plugin_of(replace=lambda: {'f(__a)': _build})
    result = runner.run('f(1)\n', [plugin], fix=True, fix_count=1)[0]
    expected = 'h(1)\n'
    t.equal(result, expected)
    t.end()


def _template_of(variables, path):
    return 'g(__a)'


@test('runner: run replaces the node with the template a replacement function gives')
def _(t):
    plugin = _plugin_of(replace=lambda: {'f(__a)': _template_of})
    result = runner.run('f(1)  # c\n', [plugin], fix=True, fix_count=1)[0]
    expected = 'g(1)  # c\n'
    t.equal(result, expected)
    t.end()


@test('runner: run reports a replacement function that gives a template in check mode')
def _(t):
    plugin = _plugin_of(replace=lambda: {'f(__a)': _template_of})
    _, places = runner.run('f(1)\n', [plugin], fix=False, fix_count=1)
    result = len(places)
    t.equal(result, 1)
    t.end()


@test('runner: run does not call a replacement function in check mode')
def _(t):
    plugin = _plugin_of(replace=lambda: {'f(__a)': _rename})
    result = runner.run('f(1)\n', [plugin], fix=False, fix_count=1)[0]
    expected = 'f(1)\n'
    t.equal(result, expected)
    t.end()


def _plugin_of(**extra):
    return SimpleNamespace(name='p', rules={'r': SimpleNamespace(report=lambda: 'use g', **extra)})


@test('runner: a rule sees the tree fixed by the rule before it in the same pass')
def _(t):
    first = _includer().rules['r']
    second = SimpleNamespace(report=lambda: 'use h', replace=lambda: {'g(__a)': 'h(__a)'})
    plugin = SimpleNamespace(name='p', rules={'first': first, 'second': second})
    result = runner.run('f(1)\n', [plugin], fix=True, fix_count=1)[0]
    expected = 'h(1)\n'
    t.equal(result, expected)
    t.end()


@test('runner: run in fix mode does not apply a fix to a node replaced in the same pass')
def _(t):
    from splin.plugins import tapify

    source = 'def f(t):\n    t.equal(g(1), (1, 2))\n    t.end()\n'
    code, places = runner.run(source, [tapify], fix=True, fix_count=4)
    expected = (
        'def f(t):\n    result = g(1)\n    expected = (1, 2)\n'
        '    t.deep_equal(result, expected)\n    t.end()\n',
        [],
    )
    t.deep_equal((code, places), expected)
    t.end()


def _options_plugin(**kwargs):
    parts = {'report': lambda: 'm', 'traverse': lambda *, push: {'Name': push}, **kwargs}
    return SimpleNamespace(name='p', rules={'r': SimpleNamespace(**parts)})


@test('runner: run gives options to traverse')
def _(t):
    seen = []

    def traverse(*, push, options):
        seen.append(options)
        return {'Name': push}

    plugin = _options_plugin(traverse=traverse)
    runner.run('a\n', [plugin], fix=False, fix_count=1, rules={'p/r': ['on', {'a': 1}]})
    expected = [{'a': 1}]
    t.deep_equal(seen, expected)
    t.end()


@test('runner: run gives empty options to traverse when no config')
def _(t):
    seen = []

    def traverse(*, push, options):
        seen.append(options)
        return {'Name': push}

    runner.run('a\n', [_options_plugin(traverse=traverse)], fix=False, fix_count=1)
    expected = [{}]
    t.deep_equal(seen, expected)
    t.end()


@test('runner: run gives the path and the options to report')
def _(t):
    def report(path, options):
        return f'{path.node.value} {options["word"]}'

    plugin = _options_plugin(report=report)
    rules = {'p/r': ['on', {'word': 'bad'}]}
    _, places = runner.run('a\n', [plugin], fix=False, fix_count=1, rules=rules)
    expected = ['a bad']
    t.deep_equal([place.message for place in places], expected)
    t.end()


@test('runner: run gives only the options to report when it asks for no path')
def _(t):
    def report(options):
        return options['word']

    plugin = _options_plugin(report=report)
    rules = {'p/r': ['on', {'word': 'bad'}]}
    _, places = runner.run('a\n', [plugin], fix=False, fix_count=1, rules=rules)
    expected = ['bad']
    t.deep_equal([place.message for place in places], expected)
    t.end()


@test('runner: run gives the options to report of a replacement')
def _(t):
    plugin = _plugin()
    plugin.rules['r'].report = lambda options: options['word']
    rules = {'p/r': ['on', {'word': 'use g'}]}
    _, places = runner.run('f(1)\n', [plugin], fix=False, fix_count=1, rules=rules)
    expected = ['use g']
    t.deep_equal([place.message for place in places], expected)
    t.end()


@test('runner: run gives the options to fix')
def _(t):
    def fix(path, options):
        path.node.value = options['name']

    plugin = _options_plugin(fix=fix)
    rules = {'p/r': ['on', {'name': 'b'}]}
    result = runner.run('a\n', [plugin], fix=True, fix_count=1, rules=rules)[0]
    expected = 'b\n'
    t.equal(result, expected)
    t.end()


@test('runner: run keeps the call of fix with the path only')
def _(t):
    def fix(path):
        path.node.value = 'c'

    result = runner.run('a\n', [_options_plugin(fix=fix)], fix=True, fix_count=1)[0]
    expected = 'c\n'

    t.equal(result, expected)
    t.end()


@test('runner: run in fix mode reports a rule that has no fix')
def _(t):
    code, places = runner.run('a\n', [_options_plugin()], fix=True, fix_count=1)
    expected = ('a\n', 1)
    t.deep_equal((code, len(places)), expected)
    t.end()


@test('runner: run does not run a rule with the state off')
def _(t):
    _, places = runner.run('a\n', [_options_plugin()], fix=False, fix_count=1, rules={'p/r': 'off'})
    expected = []
    t.deep_equal(places, expected)
    t.end()


@test('runner: an Includer gets the options in its report')
def _(t):
    plugin = _includer()
    plugin.rules['r'].report = lambda options: options['word']
    rules = {'p/r': ['on', {'word': 'use g'}]}
    _, places = runner.run('f(1)\n', [plugin], fix=False, fix_count=1, rules=rules)
    expected = ['use g']
    t.deep_equal([place.message for place in places], expected)
    t.end()


def _declarator():
    def declare():
        return {'compare': 'from splin.operator import compare'}

    return SimpleNamespace(name='p', rules={'r': SimpleNamespace(declare=declare)})


@test('runner: a Declarator reports a name that is referenced but not defined')
def _(t):
    _, places = runner.run('compare(1)\n', [_declarator()], fix=False, fix_count=1)
    expected = ["Declare 'compare', it referenced but not defined"]
    t.deep_equal([place.message for place in places], expected)
    t.end()


@test('runner: a Declarator does not report a name that is defined')
def _(t):
    code = 'from splin.operator import compare\ncompare(1)\n'
    _, places = runner.run(code, [_declarator()], fix=False, fix_count=1)
    expected = []
    t.deep_equal(places, expected)
    t.end()


@test('runner: a Declarator does not report a name it does not declare')
def _(t):
    _, places = runner.run('other(1)\n', [_declarator()], fix=False, fix_count=1)
    expected = []
    t.deep_equal(places, expected)
    t.end()


@test('runner: a Declarator in fix mode adds the declaration')
def _(t):
    code, _ = runner.run('compare(1)\n', [_declarator()], fix=True, fix_count=1)
    expected = 'from splin.operator import compare\ncompare(1)\n'
    t.equal(code, expected)
    t.end()


@test('runner: run gives options to replace and match')
def _(t):
    seen = []

    def replace(*, options):
        seen.append(('replace', options))
        return {'f(__a)': 'g(__a)'}

    def match(*, options):
        seen.append(('match', options))
        return {}

    plugin = _options_plugin(replace=replace, match=match, traverse=None)
    runner.run('f(1)\n', [plugin], fix=False, fix_count=1, rules={'p/r': ['on', {'a': 1}]})
    expected = [('match', {'a': 1}), ('replace', {'a': 1})]
    result = sorted(seen)
    t.deep_equal(result, expected)
    t.end()


@test('runner: a replacer keeps the comment of the first line of a block')
def _(t):
    template = 'for __a in list(__b):\n    __body'
    rule = SimpleNamespace(
        report=lambda: 'm', replace=lambda: {template: 'for __a in __b:\n    __body'}
    )
    plugin = SimpleNamespace(name='p', rules={'r': rule})
    result = splin('for x in list(y):  # c\n    f()\n', plugins=[plugin])[0]
    expected = 'for x in y:  # c\n    f()\n'
    t.equal(result, expected)
    t.end()


def _unlisted(source):
    template = 'for __a in list(__b):\n    __body'
    rule = SimpleNamespace(
        report=lambda: 'm', replace=lambda: {template: 'for __a in __b:\n    __body'}
    )
    plugin = SimpleNamespace(name='p', rules={'r': rule})
    return splin(source, plugins=[plugin])[0]


@test('runner: a replacer keeps a one-line body on its line')
def _(t):
    result = _unlisted('for x in list(y): f(); g()  # c\n')
    expected = 'for x in y: f(); g()  # c\n'
    t.equal(result, expected)
    t.end()


@test('runner: a replacer matches a one-line block inside a block')
def _(t):
    template = 'try:\n    __body\nexcept __e:\n    pass'
    rule = SimpleNamespace(
        report=lambda: 'm', replace=lambda: {template: 'with s(__e):\n    __body'}
    )
    plugin = SimpleNamespace(name='p', rules={'r': rule})
    result = splin('try: a()\nexcept E: pass\n', plugins=[plugin])[0]
    expected = 'with s(E): a()\n'
    t.equal(result, expected)
    t.end()


@test('runner: a replacer makes a block of a one-line body for a compound statement')
def _(t):
    template = 'for __a in list(__b):\n    __body'
    replacement = 'for __a in __b:\n    if __a:\n        __body'
    rule = SimpleNamespace(report=lambda: 'm', replace=lambda: {template: replacement})
    plugin = SimpleNamespace(name='p', rules={'r': rule})
    result = splin('for x in list(y): f()  # c\n', plugins=[plugin])[0]
    expected = 'for x in y:  # c\n    if x:\n        f()\n'
    t.equal(result, expected)
    t.end()


def _one(**exports):
    rule = SimpleNamespace(**exports)
    return SimpleNamespace(name='p', rules={'r': rule})


@test('runner: the exclude option is applied to a replacer')
def _(t):
    plugin = _one(report=lambda: 'm', replace=lambda: {'foo(__a)': 'bar(__a)'})
    rules = {'p/r': ['on', {'exclude': 'foo(1)'}]}
    result = splin('foo(1)\nfoo(2)\n', plugins=[plugin], rules=rules)[0]
    expected = 'foo(1)\nbar(2)\n'
    t.equal(result, expected)
    t.end()


@test('runner: the exclude option is applied to a traverser')
def _(t):
    plugin = _one(report=lambda: 'm', traverse=lambda *, push: {'Call': push})
    rules = {'p/r': ['on', {'exclude': ['Call']}]}
    result = splin('foo(1)\n', plugins=[plugin], rules=rules)[1]
    expected = []
    t.deep_equal(result, expected)
    t.end()


@test('runner: a traverser has stores')
def _(t):
    def traverse(*, store, list_store, upstore, uplist):
        def enter(path):
            name = path.node.value
            store(name, name.upper())
            list_store(name)
            list_store(name)
            upstore(name, {'a': 1})
            upstore(name, {'b': 2})
            uplist('names', name)

        def leave(_path):
            lists = (list_store(), uplist(), store.entries())
            seen.append((store(), upstore('x'), upstore(), *lists))

        return {'Name': enter, 'Module': {'exit': leave}}

    seen = []
    splin('x\n', fix=False, plugins=[_one(report=str, traverse=traverse)])
    stored = {'a': 1, 'b': 2}
    expected = [(['X'], stored, [stored], ['x'], [['x']], [('x', 'X')])]
    t.deep_equal(seen, expected)
    t.end()


@test('runner: path_store gives the paths that are not removed')
def _(t):
    def traverse(*, push, path_store):
        def leave(_path):
            for path in path_store():
                push(path)

        return {'Name': path_store, 'Module': {'exit': leave}}

    plugin = _one(report=lambda path: path.node.value, traverse=traverse)
    places = splin('a = b\n', fix=False, plugins=[plugin])[1]
    result = [place.message for place in places]
    expected = ['a', 'b']
    t.deep_equal(result, expected)
    t.end()


@test('runner: an exit visitor of a template runs after the children')
def _(t):
    order = []

    def traverse(*, push):
        def add(text):
            return lambda _path: order.append(text)

        return {'foo(__a)': {'enter': add('enter'), 'exit': add('exit')}, '1': add('child')}

    splin('foo(1)\n', plugins=[_one(report=str, traverse=traverse)])
    expected = ['enter', 'child', 'exit']
    t.deep_equal(order, expected)
    t.end()


@test('runner: a syntax error is a place of the parser rule')
def _(t):
    place = splin('x = (\n', plugins=[])[1][0]
    result = (place.rule, place.position.line)
    expected = ('parser', 2)
    t.deep_equal(result, expected)
    t.end()


@test('runner: times holds the time of each rule')
def _(t):
    times = {}
    plugin = _one(report=lambda: 'm', replace=lambda: {'foo(__a)': 'bar(__a)'})
    with runner.timed(times):
        splin('foo(1)\n', plugins=[plugin])
    result = list(times)
    expected = ['p/r']
    t.deep_equal(result, expected)
    t.end()
