import os
from pathlib import Path
from types import SimpleNamespace

import tapify

from splin import splin
from splin.operator import when_tests_ends

__all__ = ['create_test']

FIX_COUNT = 4


tapify.call_when_tests_ends('SPLIN_INSTRUMENT', when_tests_ends)


def _plugin_of(target):
    if hasattr(target, 'rules'):
        return target
    *_, plugin_name, rule_name = target.__name__.split('.')
    return SimpleNamespace(name=plugin_name, rules={rule_name.replace('_', '-'): target})


def _read(directory, name):
    return (directory / 'fixture' / name).read_text()


def _rules(plugin, options):
    return {plugin.name: ['on', options]}


def _places(plugin, source, rules, addons=()):
    _, places = splin(source, fix=False, plugins=[plugin, *addons], rules=rules)
    return [place.message for place in places]


def _report(ops, result, messages):
    if isinstance(messages, str):
        return ops['equal'](result[0] if result else None, messages)
    return ops['deep_equal'](result, messages)


def _fixed(plugin, source, rules, addons=()):
    code, _ = splin(source, fix=True, plugins=[plugin, *addons], rules=rules, fix_count=FIX_COUNT)
    return code


def _transform(directory, ops, name, code, output=None):
    if code == _read(directory, f'{name}.py'):
        return ops['fail']("'input' == 'output', use 'no_transform()'")
    if output is not None:
        return ops['equal'](code, output)
    if os.environ.get('UPDATE') == '1':
        (directory / 'fixture' / f'{name}-fix.py').write_text(code)
    return ops['equal'](code, _read(directory, f'{name}-fix.py'))


def _report_operators(directory, plugin):
    """The report operators that take the name of a fixture."""

    def places(name, rules=None, addons=()):
        return _places(plugin, _read(directory, f'{name}.py'), rules, addons)

    def fixed_places(name, rules=None):
        source = _fixed(plugin, _read(directory, f'{name}.py'), rules)
        return _places(plugin, source, rules)

    def report(ops):
        return lambda name, messages, addons=(): _report(ops, places(name, None, addons), messages)

    def report_with_options(ops):
        return lambda name, messages, options: _report(
            ops, places(name, _rules(plugin, options)), messages
        )

    def no_report(ops):
        return lambda name, addons=(): _report(ops, places(name, None, addons), [])

    def no_report_with_options(ops):
        return lambda name, options: _report(ops, places(name, _rules(plugin, options)), [])

    def no_report_after_transform(ops):
        return lambda name: _report(ops, fixed_places(name), [])

    def no_report_after_transform_with_options(ops):
        return lambda name, options: _report(ops, fixed_places(name, _rules(plugin, options)), [])

    return {
        'report': report,
        'report_with_options': report_with_options,
        'no_report': no_report,
        'no_report_with_options': no_report_with_options,
        'no_report_after_transform': no_report_after_transform,
        'no_report_after_transform_with_options': no_report_after_transform_with_options,
    }


def _transform_operators(directory, plugin):
    """The transform operators that take the name of a fixture."""

    def source(name):
        return _read(directory, f'{name}.py')

    def fixed(name, rules=None, addons=()):
        return _fixed(plugin, source(name), rules, addons)

    def transform(ops):
        return lambda name, output=None, addons=(): _transform(
            directory, ops, name, fixed(name, None, addons), output
        )

    def transform_with_options(ops):
        return lambda name, options: _transform(
            directory, ops, name, fixed(name, _rules(plugin, options))
        )

    def no_transform(ops):
        return lambda name, addons=(): ops['equal'](fixed(name, None, addons), source(name))

    def no_transform_with_options(ops):
        return lambda name, options: ops['equal'](
            fixed(name, _rules(plugin, options)), source(name)
        )

    return {
        'transform': transform,
        'transform_with_options': transform_with_options,
        'no_transform': no_transform,
        'no_transform_with_options': no_transform_with_options,
    }


def _code_operators(plugin):
    """The operators that take the source itself."""

    def report_code(ops):
        return lambda source, messages: _report(ops, _places(plugin, source, None), messages)

    def no_report_code(ops):
        return lambda source: _report(ops, _places(plugin, source, None), [])

    def transform_code(ops):
        return lambda source, output: ops['equal'](_fixed(plugin, source, None), output)

    def no_transform_code(ops):
        return lambda source: ops['equal'](_fixed(plugin, source, None), source)

    return {
        'report_code': report_code,
        'no_report_code': no_report_code,
        'transform_code': transform_code,
        'no_transform_code': no_transform_code,
    }


def _operators(directory, plugin):
    return {
        **_report_operators(directory, plugin),
        **_transform_operators(directory, plugin),
        **_code_operators(plugin),
    }


def create_test(spec_file, target):
    operators = _operators(Path(spec_file).parent, _plugin_of(target))
    return tapify.test.extend(operators)
