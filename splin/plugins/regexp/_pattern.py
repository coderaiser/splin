from splin import template
from splin.operator import is_simple, replace_with
from splin.plugins._test_context import is_test
from splin.types import isAttribute, isName, isSimpleString

SPECIAL = frozenset('.^$*+?{}[]\\|()')
METHODS = ('compile', 'findall', 'finditer', 'fullmatch', 'match', 'search', 'split', 'sub')


def _arguments(path, methods, count=None):
    node = path.node
    func = node.func
    if not isAttribute(func) or not isName(func.value) or func.value.value != 're':
        return None
    args = list(node.args)
    if func.attr.value not in methods or not args or (count and len(args) != count):
        return None
    if any(arg.keyword or arg.star for arg in args[:count]):
        return None
    return [arg.value for arg in args]


def _text(node):
    if not isSimpleString(node):
        return None
    value = node.evaluated_value
    return value if isinstance(value, str) else None


def _is_literal(text):
    return bool(text) and not SPECIAL & set(text)


def plain_call(path, method, *, prefix='', suffix=''):
    args = _arguments(path, (method,), 2)
    if args is None or _text(args[0]) is None or not is_simple(args[1]) or not is_test(path):
        return None
    text = _text(args[0]).removeprefix(prefix)
    if not text.endswith(suffix):
        return None
    literal = text.removesuffix(suffix)
    if not _is_literal(literal):
        return None
    return {'__a': template(repr(literal)), '__b': args[1]}


def plain_replace(path):
    args = _arguments(path, ('sub',), 3)
    if args is None or not is_simple(args[2]):
        return None
    old, new = _text(args[0]), _text(args[1])
    if not _is_literal(old) or new is None or '\\' in new:
        return None
    return {'__a': args[0], '__b': args[1], '__c': args[2]}


def fixer(path, variables, code):
    replace_with(path, template(code, variables))


def pattern_of(path):
    args = _arguments(path, METHODS)
    if args is None or not isSimpleString(args[0]):
        return None
    text = args[0].raw_value
    if 'r' not in args[0].prefix.lower() and '\\' in text:
        return None
    return text


def set_pattern(path, text):
    node = path.node.args[0].value
    value = template(f'{node.prefix}{node.quote}{text}{node.quote}')
    replace_with(path.get('args.0.value'), value)
