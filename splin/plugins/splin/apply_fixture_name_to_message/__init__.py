from splin import template
from splin.operator import compare, replace_with
from splin.types import is_simple_string

CALLS = [
    't.report(__a, __b)',
    't.no_report(__a)',
    't.transform(__a)',
    't.no_transform(__a)',
]
TESTS = ['test(__a)', 'test.only(__a)', 'test.skip(__a)']
FIXTURE = ['report', 'transform']
NAMES = [*FIXTURE, 'no report', 'no transform']


def report():
    return "Apply 'fixture' name to 'message'"


def _decorated_title(path):
    for index, decorator in enumerate(getattr(path.node, 'decorators', [])):
        if any(compare(decorator.decorator, found) for found in TESTS):
            title = path.get(f'decorators.{index}.decorator.args.0.value')
            if is_simple_string(title.node):
                return title
    return None


def _test_title(path):
    while path is not None:
        title = _decorated_title(path)
        if title is not None:
            return title
        path = path.parent
    return None


def _fixture_name(argument):
    if not is_simple_string(argument.value):
        return None
    name = argument.value.evaluated_value
    return name if isinstance(name, str) else None


def _is_changed(variables, path):
    name = _fixture_name(variables['__a'])
    if not name or name in FIXTURE or ')' in name:
        return False
    title = _test_title(path)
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
    title = _test_title(path)
    name = _fixture_name(variables['__a'])
    replace_with(title, template(repr(_rename(title.node.evaluated_value, name))))


def match():
    return dict.fromkeys(CALLS, _is_changed)


def replace():
    return dict.fromkeys(CALLS, _transform)
