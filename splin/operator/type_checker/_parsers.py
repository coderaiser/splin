import inspect
import operator
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from splin import babel

__all__ = ['parse']


_ARROW = re.compile(r' ->\s?')


_POSITIONAL = (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)


_COMPARATORS = {
    '=': operator.eq,
    '!=': operator.ne,
    '>': operator.gt,
    '<': operator.lt,
    '>=': operator.ge,
    '<=': operator.le,
}


@dataclass(frozen=True)
class Checker:
    result: bool
    selector: str
    negate: bool
    check: object

    def matches(self, path, options):
        value = _select(path, self.selector) if self.selector else path
        if self.negate and _is_falsy(value):
            return True
        if isinstance(self.check, str):
            return value is not None and (_type_of(value) == self.check) != self.negate
        if not callable(self.check):
            return False
        return bool(_call(self.check, value, options)) != self.negate


def _is_falsy(value):
    return value is None or (isinstance(value, int | float | str) and not value)


def parse(rules):
    checkers = [_parse_rule(rule) for rule in rules]
    if not any(checker.result for checker in checkers):
        message = "Type checker has no successful route ('+'), it will always fail"
        raise ValueError(message)
    return checkers


def _parse_rule(rule):
    if isinstance(rule, (list, tuple)):
        return _parse_tuple(*rule)
    if isinstance(rule, str) and ' -> ' in rule:
        return _parse_text(rule)
    return _checker('+', rule)


def _parse_tuple(operation, *rest):
    if not rest:
        return _parse_text(operation)
    if len(rest) == 1:
        return _checker(operation, *rest)
    return _checker(operation, _comparison(*rest))


def _parse_text(text):
    operation, _, target = text.rpartition(' ')
    if target == '+':
        return _checker(operation, bool)
    if target == '-':
        return _checker(f'{operation} !', bool)
    if target.startswith('!'):
        return _checker(f'{operation} !', target[1:])
    return _checker(operation, target)


def _checker(operation, check):
    sign, _, command = operation.partition(':')
    selector, negation = '', ''
    if command:
        selector, *rest = _ARROW.split(command)
        negation = rest[0] if rest else ''
    if negation not in ('', '!'):
        message = f"'!' or nothing expected after '->', got '{negation}' in: '{operation}'"
        raise ValueError(message)
    if isinstance(check, str) and ':' in check:
        message = f"Type name includes ':', most likely the arrow ' -> ' is missing: '{check}'"
        raise ValueError(message)
    return Checker(sign == '+', selector.strip(), bool(negation), check)


def _comparison(sign, expected):
    if sign not in _COMPARATORS:
        message = f"Unknown comparison: '{sign}'"
        raise ValueError(message)
    compare = _COMPARATORS[sign]

    def check(value, options):
        wanted = _call(expected, value, options) if callable(expected) else expected
        if value is None and sign not in ('=', '!='):
            return False
        return compare(value, wanted)

    return check


def _call(function, value, options):
    if _takes_options(function):
        return function(value, options)
    return function(value)


def _takes_options(function):
    if getattr(function, 'is_type_checker', False):
        return True
    try:
        parameters = inspect.signature(function).parameters.values()
    except ValueError:
        return False
    positional = [parameter for parameter in parameters if parameter.kind in _POSITIONAL]
    return len(positional) > 1


def _select(value, selector):
    for part in selector.split('.'):
        if value is None:
            return None
        value = _get(value, part)
    return value


def _get(value, part):
    if isinstance(value, Mapping):
        return value.get(part)
    if isinstance(value, Sequence):
        if part == 'length':
            return len(value)
        if part.isdigit() and int(part) < len(value):
            return value[int(part)]
    if part == 'parentPath':
        return getattr(value, part, getattr(value, 'parent', None))
    return getattr(value, part, None)


def _type_of(value):
    if isinstance(value, Mapping):
        return value.get('type')
    return babel.type_of(getattr(value, 'node', value))
