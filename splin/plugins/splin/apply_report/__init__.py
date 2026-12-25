from splin import template
from splin.operator import compare, extract, replace_with
from splin.types import isDict, isName, isSimpleString, type_of

STRINGS = ('ConcatenatedString', 'FormattedString', 'SimpleString')
PLACEHOLDERS = ('__a', '__b', '__c')
PAIR = 2
TRIPLE = 3
MESSAGES = ('no_report', 'no_report_after_transform', 'no_transform')


def report(path):
    name, args = _name_of(path), path.node.args
    if name in MESSAGES and len(args) == PAIR and _is_string(args[1].value):
        return f"Use 't.{name}(__a)' instead of 't.{name}(__a, __b)'"
    if name == 'no_report_with_options' and len(args) == TRIPLE:
        return f"Use 't.{name}(__a, __c)' instead of 't.{name}(__a, __b, __c)'"
    return f"Use 't.{_target(name, args)[0]}()' instead of 't.{name}()'"


def traverse(*, push):
    def visit(path):
        if _is_operator(path) and _target(_name_of(path), path.node.args):
            push(path)

    return {'Call': visit}


def fix(path):
    name, args = _target(_name_of(path), path.node.args)
    variables = dict(zip(PLACEHOLDERS, args, strict=False))
    text = ', '.join(variables)
    replace_with(path, template(f't.{name}({text})', variables))


def _is_operator(path):
    return compare(path.node.func, 't.__a')


def _name_of(path):
    return path.node.func.attr.value


def _is_string(node):
    return type_of(node) in STRINGS


def _is_plain(args):
    return all(not arg.keyword and not arg.star for arg in args)


def _target(name, args):
    if not _is_plain(args):
        return None
    if name in MESSAGES and len(args) == PAIR:
        return _no_message(name, args)
    if name == 'report':
        return _report_target(args)
    if name == 'no_report_with_options':
        return _no_report_target(name, args)
    return None


def _report_target(args):
    if len(args) == 1:
        return 'no_report', args
    if len(args) == TRIPLE and _has_options(args[2].value):
        return 'report_with_options', args
    return None


def _no_report_target(name, args):
    if len(args) == 1:
        return 'no_report', args
    if len(args) == TRIPLE:
        return name, [args[0], args[2]]
    return None


def _no_message(name, args):
    value = args[1].value
    if _is_string(value):
        return name, args[:1]
    if name != 'no_report' or not isDict(value) or not value.elements:
        return None
    first = value.elements[0]
    if not _is_entry(first):
        return None
    if not isName(first.value):
        return 'no_report_with_options', args
    rule = first.value.value.replace('_', '-')
    addons = template(f"[['{rule}', __a]]", {'__a': first.value})
    return name, [args[0], addons]


def _is_entry(element):
    return isSimpleString(getattr(element, 'key', None))


def _has_options(node):
    if not isDict(node) or not node.elements:
        return False
    first = node.elements[0]
    return _is_entry(first) and not isName(first.value) and extract(first.key) is not None
