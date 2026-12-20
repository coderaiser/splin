from splin.operator import compare
from splin.types import is_simple_string

TESTS = ['test(__a)', 'test.only(__a)', 'test.skip(__a)']


def _decorated_title(path):
    for index, decorator in enumerate(getattr(path.node, 'decorators', [])):
        if any(compare(decorator.decorator, found) for found in TESTS):
            title = path.get(f'decorators.{index}.decorator.args.0.value')
            if is_simple_string(title.node):
                return title
    return None


def test_title(path):
    while path is not None:
        title = _decorated_title(path)
        if title is not None:
            return title
        path = path.parent
    return None
