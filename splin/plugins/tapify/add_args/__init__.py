from splin import template
from splin.operator import traverse as _traverse

DECORATORS = ('test', 'test.only', 'test.skip')
KEYWORDS = ('', 'async ')
TEMPLATES = tuple(
    f'@{decorator}(__args)\n{keyword}def __name():\n    __body'
    for decorator in DECORATORS
    for keyword in KEYWORDS
)


def report():
    return "Argument 't' is missing"


def _uses_t(_variables, path):
    uses = []
    _traverse(path, {'Name': lambda name: uses.append(name.node.value == 't')})
    return any(uses)


def _transform(_variables, path):
    path.node.params = template('def _(t):\n    pass', statement=True).params


def match():
    return dict.fromkeys(TEMPLATES, _uses_t)


def replace():
    return dict.fromkeys(TEMPLATES, _transform)
