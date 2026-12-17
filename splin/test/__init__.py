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


def _operators(directory, plugin):
    def report(ops):
        def operator(name, messages):
            _, places = splin(_read(directory, f'{name}.py'), fix=False, plugins=[plugin])
            result = [place.message for place in places]
            if isinstance(messages, str):
                return ops['equal'](result[0] if result else None, messages)
            return ops['deep_equal'](result, messages)

        return operator

    def no_report(ops):
        return lambda name: report(ops)(name, [])

    def transform(ops):
        def operator(name):
            source = _read(directory, f'{name}.py')
            code, _ = splin(source, fix=True, plugins=[plugin], fix_count=FIX_COUNT)
            if os.environ.get('UPDATE') == '1':
                (directory / 'fixture' / f'{name}-fix.py').write_text(code)
            return ops['equal'](code, _read(directory, f'{name}-fix.py'))

        return operator

    def no_transform(ops):
        def operator(name):
            source = _read(directory, f'{name}.py')
            code, _ = splin(source, fix=True, plugins=[plugin], fix_count=FIX_COUNT)
            return ops['equal'](code, source)

        return operator

    return {
        'report': report,
        'no_report': no_report,
        'transform': transform,
        'no_transform': no_transform,
    }


def create_test(spec_file, target):
    operators = _operators(Path(spec_file).parent, _plugin_of(target))
    return tapify.test.extend(operators)
