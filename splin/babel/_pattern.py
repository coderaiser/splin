import dataclasses
import functools
import re

import libcst as cst
import libcst.matchers as m

from splin.babel._draft import Draft, unwrap

_FORMAT_TYPES = (
    cst.MaybeSentinel,
    cst.Comma,
    cst.Dot,
    cst.AssignEqual,
    cst.BaseParenthesizableWhitespace,
)
_FORMAT_NAMES = ("lpar", "rpar")
_PLACEHOLDER = re.compile(r"(__[A-Za-z]\w*)")


def _placeholder(node):
    if isinstance(node, cst.Name):
        found = _PLACEHOLDER.fullmatch(node.value)
        return found.group(1) if found else None
    return None


def _save(name):
    return m.SaveMatchedNode(m.DoNotCare(), name)


def _compile_value(value):
    if isinstance(value, cst.CSTNode):
        return _compile(value)
    if isinstance(value, (list, tuple)):
        return [_compile(item) for item in value]
    return value


def _compile(node):
    name = _placeholder(node)
    if name:
        return _save(name)
    if isinstance(node, cst.Arg):
        name = _placeholder(node.value)
        if name == "__args":
            return m.ZeroOrMore()
        if name and not node.keyword and not node.star:
            return _save(name)
    fields = {}
    for field in dataclasses.fields(node):
        value = getattr(node, field.name)
        if field.name in _FORMAT_NAMES or isinstance(value, _FORMAT_TYPES):
            continue
        fields[field.name] = _compile_value(value)
    return getattr(m, type(node).__name__)(**fields)


@functools.cache
def compile_pattern(template):
    return _compile(cst.parse_expression(template))


def root_name(template):
    return type(cst.parse_expression(template)).__name__


def get_template_values(node, template):
    node = getattr(node, "node", node)
    found = m.extract(unwrap(node), compile_pattern(template))
    if found is None:
        return None
    return {name: Draft(value, node._table) for name, value in found.items()}
