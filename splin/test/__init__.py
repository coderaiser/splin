import os
from pathlib import Path
from types import SimpleNamespace

import tapify

from splin import splin

__all__ = ['create_test']

FIX_COUNT = 4


def _plugin_of(target):
    if hasattr(target, 'rules'):
        return target
    rule = target
    *_, plugin_name, rule_name = rule.__name__.split('.')
    return SimpleNamespace(name=plugin_name, rules={rule_name.replace('_', '-'): rule})


def _read(directory, name):
    return (directory / 'fixture' / name).read_text()


def _rules(plugin, options):
    return {plugin.name: ['on', options]}


def _report(plugin, ops, source, messages, rules):
    _, places = splin(source, fix=False, plugins=[plugin], rules=rules)
    result = [place.message for place in places]
    if isinstance(messages, str):
        return ops['equal'](result[0] if result else None, messages)
    return ops['deep_equal'](result, messages)


def _transformed(directory, plugin, name, rules):
    source = _read(directory, f'{name}.py')
    code, _ = splin(source, fix=True, plugins=[plugin], rules=rules, fix_count=FIX_COUNT)
    return code


def _transform(directory, plugin, ops, name, rules):
    code = _transformed(directory, plugin, name, rules)
    if os.environ.get('UPDATE') == '1':
        (directory / 'fixture' / f'{name}-fix.py').write_text(code)
    return ops['equal'](code, _read(directory, f'{name}-fix.py'))


def _no_transform(directory, plugin, ops, name, rules):
    code = _transformed(directory, plugin, name, rules)
    return ops['equal'](code, _read(directory, f'{name}.py'))


def _operators(directory, plugin):
    def report(ops):
        return lambda name, messages: _report(
            plugin, ops, _read(directory, f'{name}.py'), messages, None
        )

    def report_with_options(ops):
        return lambda name, messages, options: _report(
            plugin, ops, _read(directory, f'{name}.py'), messages, _rules(plugin, options)
        )

    def no_report(ops):
        return lambda name: _report(plugin, ops, _read(directory, f'{name}.py'), [], None)

    def no_report_with_options(ops):
        return lambda name, options: _report(
            plugin, ops, _read(directory, f'{name}.py'), [], _rules(plugin, options)
        )

    def transform(ops):
        return lambda name: _transform(directory, plugin, ops, name, None)

    def transform_with_options(ops):
        return lambda name, options: _transform(
            directory, plugin, ops, name, _rules(plugin, options)
        )

    def no_transform(ops):
        return lambda name: _no_transform(directory, plugin, ops, name, None)

    def no_transform_with_options(ops):
        return lambda name, options: _no_transform(
            directory, plugin, ops, name, _rules(plugin, options)
        )

    return {
        'report': report,
        'report_with_options': report_with_options,
        'no_report': no_report,
        'no_report_with_options': no_report_with_options,
        'transform': transform,
        'transform_with_options': transform_with_options,
        'no_transform': no_transform,
        'no_transform_with_options': no_transform_with_options,
    }


def create_test(spec_file, target):
    operators = _operators(Path(spec_file).parent, _plugin_of(target))
    return tapify.test.extend(operators)
