import functools
import re

from splin import babel

__all__ = ['compare', 'get_template_values', 'root_name']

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
    if babel.type_of(node) == 'Name' and _PLACEHOLDER.fullmatch(node.value):
        return node.value
    return None


def _slot(template):
    name = _name(template)
    if name:
        return name
    kind = babel.type_of(template)
    if kind == 'SimpleStatementLine' and babel.type_of(template.body[0]) == 'Expr':
        return _name(template.body[0].value)
    if kind != 'Arg' or template.keyword or template.star:
        return None
    return _name(template.value)


def _match_slot(nodes, slot, rest, values):
    for index in range(len(nodes) + 1):
        if _match_list(nodes[index:], rest, values):
            if slot == _BODY:
                values[slot] = nodes[:index]
            return True
    return False


def _match_list(nodes, templates, values):
    if not templates:
        return not nodes
    head, *rest = templates
    slot = _slot(head)
    if slot in _LISTS:
        return _match_slot(nodes, slot, rest, values)
    return bool(nodes) and _match(nodes[0], head, values) and _match_list(nodes[1:], rest, values)


def _match(node, template, values):
    if isinstance(template, list):
        return isinstance(node, list) and _match_list(node, template, values)
    if not babel.is_node(template):
        return node == template
    slot = _slot(template)
    if slot:
        values[slot] = node
        return True
    if not babel.is_node(node) or babel.type_of(node) != babel.type_of(template):
        return False
    if babel.is_simple_string(template):
        return node.evaluated_value == template.evaluated_value
    return all(
        _match(getattr(node, key), getattr(template, key), values) for key in babel.keys(template)
    )


def root_name(template):
    return babel.type_of(_parse(template))


def get_template_values(node, template):
    values = {}
    if _match(getattr(node, 'node', node), _parse(template), values):
        return values
    return None


def compare(node, template):
    return get_template_values(node, template) is not None
