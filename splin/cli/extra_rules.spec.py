import tempfile
from pathlib import Path

from tapify import test

from splin.cli.extra_rules import InvalidTransformError, rules_dir_plugin, transform_plugin


def _directory():
    directory = Path(tempfile.mkdtemp())
    (directory / 'swap_f.py').write_text("def report():\n    return 'm'\n")
    return directory


@test('extra_rules: rules_dir_plugin names the rules with dashes')
def _(t):
    result = sorted(rules_dir_plugin(_directory()).rules)
    expected = ['swap-f']
    t.deep_equal(result, expected)
    t.end()


@test('extra_rules: rules_dir_plugin is called rulesdir')
def _(t):
    t.equal(rules_dir_plugin(_directory()).name, 'rulesdir')
    t.end()


@test('extra_rules: transform_plugin makes a Replacer')
def _(t):
    rule = transform_plugin('f(__a) -> g(__a)').rules['transform']
    result = rule.replace()
    expected = {'f(__a)': 'g(__a)'}
    t.deep_equal(result, expected)
    t.end()


@test('extra_rules: transform_plugin has a report')
def _(t):
    result = transform_plugin('a -> b').rules['transform'].report()
    t.equal(result, 'Transform')
    t.end()


@test('extra_rules: transform_plugin raises for text with no arrow')
def _(t):
    try:
        transform_plugin('a')
    except InvalidTransformError as error:
        result = str(error)
    t.equal(result, 'a')
    t.end()
