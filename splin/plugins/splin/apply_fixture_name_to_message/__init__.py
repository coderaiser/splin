from splin import template
from splin.operator import replace_with
from splin.plugins.splin._test_title import test_title
from splin.types import isSimpleString

CALLS = [
    't.report(__a, __b)',
    't.report_with_options(__a, __b, __c)',
    't.no_report(__a)',
    't.no_report(__a, __b)',
    't.no_report_after_transform(__a)',
    't.no_report_with_options(__a, __b)',
    't.transform(__a)',
    't.transform(__a, __b)',
    't.transform_with_options(__a, __b)',
    't.no_transform(__a)',
    't.no_transform_with_options(__a, __b)',
    't.compare_places(__a, __b)',
]
FIXTURE = ['report', 'transform', 'compare_places']
NAMES = [
    *FIXTURE,
    'transform with options',
    'report with options',
    'no transform with options',
    'no report after transform',
    'no report with options',
    'no report',
    'no transform',
]


def report():
    return "Apply 'fixture' name to 'message'"


def match():
    return dict.fromkeys(CALLS, _is_changed)


def replace():
    return dict.fromkeys(CALLS, _transform)


def _fixture_name(argument):
    if not isSimpleString(argument.value):
        return None
    name = argument.value.evaluated_value
    return name if isinstance(name, str) else None


def _is_changed(variables, path):
    name = _fixture_name(variables['__a'])
    if not name or name in FIXTURE or ')' in name:
        return False
    title = test_title(path)
    if title is None or not title.node.evaluated_value:
        return False
    value = title.node.evaluated_value
    return not (value.endswith(f': {name}') or f': {name}: ' in value)


def _kind(segment):
    for kind in NAMES:
        if segment == kind or segment.startswith(f'{kind} '):
            return kind
    return None


def _rename(title, name):
    values = title.split(':')
    last = values[-1].strip()
    kind = _kind(last)
    if kind is None:
        values.pop()
    else:
        values[-1] = values[-1].replace(last, kind, 1)
    if not values:
        return name
    return f'{":".join(values)}: {name}'


def _transform(variables, path):
    title = test_title(path)
    name = _fixture_name(variables['__a'])
    replace_with(title, template(repr(_rename(title.node.evaluated_value, name))))
