from splin import splin
from splin.plugins import boundaries as plugin
from splin.test import create_test

test = create_test(__file__, plugin)


CONFIG = {
    'package': 'splin',
    'external': {'libcst': ['babel']},
    'public': {},
    'allowed': {
        '': set(),
        'babel': set(),
        'cli': {''},
        'compare': set(),
        'config': set(),
        'operator': set(),
        'plugins': set(),
        'runner': {'babel', 'compare', 'operator'},
        'types': {'babel'},
    },
}


def _options(layer):
    return {**CONFIG, 'layer': layer}


@test('boundaries: report with options: a layer that is not allowed: forbidden')
def _(t):
    t.report_with_options(
        'forbidden',
        ['Layer "runner" must not import layer "plugins"'],
        _options('runner'),
    )
    t.end()


@test(
    'boundaries: report with options: a layer that is not allowed, with a message string: forbidden'
)
def _(t):
    t.report_with_options(
        'forbidden',
        'Layer "runner" must not import layer "plugins"',
        _options('runner'),
    )
    t.end()


@test('boundaries: no report with options: layers that are allowed: allowed')
def _(t):
    t.no_report_with_options('allowed', _options('runner'))
    t.end()


@test('boundaries: no report with options: the same layer, and its private files: same_layer')
def _(t):
    t.no_report_with_options('same_layer', _options('runner'))
    t.end()


@test('boundaries: report with options: a private file of an allowed layer: private')
def _(t):
    t.report_with_options(
        'private',
        ['Do not import a private file of "compare"'],
        _options('runner'),
    )
    t.end()


@test('boundaries: no report with options: a file that the layer lists as public: private')
def _(t):
    options = {**_options('runner'), 'public': {'compare': ['_table']}}
    t.no_report_with_options('private', options)
    t.end()


@test('boundaries: report with options: a file that the layer does not list as public: private')
def _(t):
    options = {**_options('runner'), 'public': {'compare': ['other']}}
    t.report_with_options('private', ['Do not import a private file of "compare"'], options)
    t.end()


@test('boundaries: report with options: a public file of another layer does not count: private')
def _(t):
    options = {**_options('runner'), 'public': {'babel': ['_table']}}
    t.report_with_options('private', ['Do not import a private file of "compare"'], options)
    t.end()


@test(
    'boundaries: report with options: a private file of a layer that is not allowed gives both: '
    'forbidden_private'
)
def _(t):
    t.report_with_options(
        'forbidden_private',
        [
            'Layer "babel" must not import layer "cli"; Do not import a private file of "cli"',
        ],
        _options('babel'),
    )
    t.end()


@test('boundaries: report with options: a library outside its layer: external')
def _(t):
    t.report_with_options(
        'external',
        ['Import "libcst" only inside: babel'] * 3,
        _options('cli'),
    )
    t.end()


@test('boundaries: no report with options: a library inside its layer: external')
def _(t):
    t.no_report_with_options('external', _options('babel'))
    t.end()


@test('boundaries: report with options: the root is a layer of its own: root')
def _(t):
    t.report_with_options(
        'root',
        ['Layer "babel" must not import layer "root"'] * 2,
        _options('babel'),
    )
    t.end()


@test('boundaries: no report with options: the root when the layer is allowed to import it: root')
def _(t):
    t.no_report_with_options('root', _options('cli'))
    t.end()


@test('boundaries: report with options: an import of everything: star')
def _(t):
    t.report_with_options(
        'star',
        ['Layer "runner" must not import layer "plugins"'],
        _options('runner'),
    )
    t.end()


@test('boundaries: no report with options: relative imports: relative')
def _(t):
    t.no_report_with_options('relative', _options('babel'))
    t.end()


@test('boundaries: no report with options: imports of other packages: third_party')
def _(t):
    t.no_report_with_options('third_party', _options('babel'))
    t.end()


@test(
    'boundaries: report with options: many names of one statement '
    'give one place with all problems: '
    'many'
)
def _(t):
    t.report_with_options(
        'many',
        [
            'Layer "types" must not import layer "runner"; '
            'Layer "types" must not import layer "config"',
        ],
        _options('types'),
    )
    t.end()


@test('boundaries: report with options: a layer that is not in the table imports nothing: allowed')
def _(t):
    t.report_with_options(
        'allowed',
        [
            'Layer "nope" must not import layer "babel"',
            'Layer "nope" must not import layer "compare"',
            'Layer "nope" must not import layer "operator"',
        ],
        _options('nope'),
    )
    t.end()


@test(
    'boundaries: report with options: options replace the table, the package and the libraries: '
    'custom'
)
def _(t):
    options = {
        'package': 'pkg',
        'layer': 'a',
        'allowed': {'a': ['b']},
        'external': {},
        'public': {},
    }
    t.report_with_options('custom', ['Layer "a" must not import layer "c"'], options)
    t.end()


@test('boundaries: no report with options: with no layer in the options: forbidden')
def _(t):
    t.no_report_with_options('forbidden', {})
    t.end()


@test('boundaries: a layer with a missing option is an error that names the option')
def _(t):
    found = []
    for name in ('package', 'allowed', 'external', 'public'):
        options = {key: value for key, value in _options('runner').items() if key != name}
        try:
            splin(
                'from splin.plugins import tapify\n',
                plugins=[plugin],
                rules={plugin.name: ['on', options]},
            )
        except KeyError as error:
            found.append(error.args[0])
    expected = ['package', 'allowed', 'external']
    t.deep_equal(found, expected)
    t.end()


@test('boundaries: with no options at all: no report: forbidden')
def _(t):
    t.no_report('forbidden')
    t.end()


@test('boundaries: no transform with options: a report in fix mode keeps the code: forbidden')
def _(t):
    t.no_transform_with_options('forbidden', _options('runner'))
    t.end()


@test(
    'boundaries: report with options: an empty list of layers for a library is no layer at all: '
    'external'
)
def _(t):
    options = {**_options('cli'), 'external': {'libcst': []}}
    t.report_with_options('external', ['Do not import "libcst"'] * 3, options)
    t.end()


CALLS = {**CONFIG, 'calls': {'core': ['print', 'input']}}


@test('boundaries: report with options: a call that the layer must not make: calls')
def _(t):
    t.report_with_options(
        'calls',
        ['Layer "core" must not call "print"', 'Layer "core" must not call "input"'],
        {**CALLS, 'layer': 'core'},
    )
    t.end()


@test('boundaries: no report with options: a call in a layer that has no list: calls')
def _(t):
    t.no_report_with_options('calls', {**CALLS, 'layer': 'cli'})
    t.end()


@test('boundaries: no report with options: calls with no calls option: calls')
def _(t):
    t.no_report_with_options('calls', _options('core'))
    t.end()


@test('boundaries: no report with options: calls with no layer in the options: calls')
def _(t):
    t.no_report_with_options('calls', {'calls': CALLS['calls']})
    t.end()


PURE = {
    'package': 'pkg',
    'layer': 'tui',
    'file': 'state',
    'allowed': {'tui': ['core']},
    'external': {},
    'public': {},
    'forbidden': {'tui.state': ['textual', 'rich', 'pkg.tui.app']},
}


@test('boundaries: report with options: a file must not import what is forbidden for it: files')
def _(t):
    t.report_with_options(
        'files',
        [
            'File "tui.state" must not import "textual"',
            'File "tui.state" must not import "rich"',
            'File "tui.state" must not import "pkg.tui.app"',
            'File "tui.state" must not import "pkg.tui.app"',
        ],
        PURE,
    )
    t.end()


@test('boundaries: no report with options: another file of the layer may import it: files')
def _(t):
    t.no_report_with_options('files', {**PURE, 'file': 'app'})
    t.end()


@test('boundaries: no report with options: forbidden with no file in the options: files')
def _(t):
    options = {key: value for key, value in PURE.items() if key != 'file'}
    t.no_report_with_options('files', options)
    t.end()


@test('boundaries: no report with options: no forbidden option: files')
def _(t):
    options = {key: value for key, value in PURE.items() if key != 'forbidden'}
    t.no_report_with_options('files', options)
    t.end()


@test(
    'boundaries: no report with options: forbidden does not match a name that only starts alike: '
    'files'
)
def _(t):
    options = {**PURE, 'forbidden': {'tui.state': ['tex', 'pkg.tui.ap']}}
    t.no_report_with_options('files', options)
    t.end()
