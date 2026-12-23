import functools
import re

from splin import babel
from splin.babel.types import isName, isParam, isSimpleString
from splin.operator.type_checker import createTypeChecker

__all__ = ['compare', 'compare_any', 'get_template_values', 'root_name']

_PLACEHOLDER = re.compile(r'__[A-Za-z]\w*')
_ARGS = '__args'
_BODY = '__body'
_LISTS = (_ARGS, _BODY)


@functools.cache
def _parse(template):
    try:
        return babel.parse_expression(template)
    except babel.ParseError:
        return babel.parse_statement(template)


def _name(node):
    if isName(node) and _PLACEHOLDER.fullmatch(node.value):
        return node.value
    return None


_is_expr_line = createTypeChecker(
    [
        '-: -> !SimpleStatementLine',
        '+: body.0 -> Expr',
    ]
)


_is_star_param = createTypeChecker(
    [
        '-: -> !Param',
        '+: star -> +',
    ]
)


_is_plain_arg = createTypeChecker(
    [
        '-: -> !Arg',
        '-: keyword -> +',
        '-: star -> +',
        '+: -> Arg',
    ]
)


def _slot(template):
    name = _name(template)
    if name:
        return name
    if _is_expr_line(template):
        return _name(template.body[0].value)
    if _is_star_param(template):
        return _name(template.name)
    if _is_plain_arg(template):
        return _name(template.value)
    return None


def _match_slot(nodes, slot, rest, values):
    for index in range(len(nodes) + 1):
        trial = dict(values)
        if _match_list(nodes[index:], rest, trial):
            values.update(trial)
            values[slot] = nodes[:index]
            return True
    return False


def _match_list(nodes, compiled, values):
    if not compiled:
        return not nodes
    (slot, matcher), *rest = compiled
    if slot in _LISTS:
        return _match_slot(nodes, slot, rest, values)
    return bool(nodes) and matcher(nodes[0], values) and _match_list(nodes[1:], rest, values)


def _compile_list(templates):
    compiled = [(_slot(template), _compile(template)) for template in templates]

    def match(node, values):
        return isinstance(node, list) and _match_list(node, compiled, values)

    return match


def _value(node):
    """'x' of the positional argument 'f(x)'."""
    if babel.is_node(node) and babel.type_of(node) == 'Arg' and not (node.keyword or node.star):
        return node.value
    return node


def _compile_slot(name):
    def match(node, values):
        if name in values:
            return _compile(_value(values[name]))(_value(node), {})
        values[name] = node
        return True

    return match


def _compile_star(name, star):
    def match(node, values):
        if not babel.is_node(node) or not isParam(node) or node.star != star:
            return False
        values[name] = node
        return True

    return match


def _compile_string(template):
    kind = babel.type_of(template)
    value = template.evaluated_value

    def match(node, _values):
        return babel.is_node(node) and babel.type_of(node) == kind and node.evaluated_value == value

    return match


def _compile_node(template):
    kind = babel.type_of(template)
    children = [(key, _compile(getattr(template, key))) for key in babel.keys(template)]

    def match(node, values):
        if not babel.is_node(node) or babel.type_of(node) != kind:
            return False
        return all(matcher(getattr(node, key), values) for key, matcher in children)

    return match


def _compile(template):
    if isinstance(template, list):
        return _compile_list(template)
    if not babel.is_node(template):
        return lambda node, _values: node == template
    slot = _slot(template)
    if slot and isParam(template):
        return _compile_star(slot, template.star)
    if slot:
        return _compile_slot(slot)
    if isSimpleString(template):
        return _compile_string(template)
    return _compile_node(template)


@functools.cache
def _matcher(template):
    return _compile(_parse(template))


def root_name(template):
    return babel.type_of(_parse(template))


def get_template_values(node, template):
    values = {}
    if isinstance(node, str):
        node = _parse(node)
    if _matcher(template)(getattr(node, 'node', node), values):
        return values
    return None


def compare(node, template):
    return get_template_values(node, template) is not None


def compare_any(node, templates):
    return any(compare(node, template) for template in templates)
