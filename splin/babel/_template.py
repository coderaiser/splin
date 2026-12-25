import re

import libcst as cst

from splin.babel._draft import Draft, unwrap
from splin.babel._table import Table

_MODULE = cst.Module(body=[])
_PLACEHOLDER = re.compile(r'(__[A-Za-z]\w*)')
_SUBSTITUTION = re.compile(r"""(["'])(__[A-Za-z]\w*)\1|(__[A-Za-z]\w*)""")


def _code(node):
    if isinstance(node, list):
        return ', '.join(_code(item) for item in node)
    node = unwrap(node)
    if isinstance(getattr(node, 'comma', None), cst.Comma):
        node = node.with_changes(comma=cst.MaybeSentinel.DEFAULT)
    return _MODULE.code_for_node(node)


def _is_block(value):
    return (
        isinstance(value, list) and bool(value) and isinstance(unwrap(value[0]), cst.BaseStatement)
    )


def _block(items, indent):
    code = ''.join(_MODULE.code_for_node(item) for item in unwrap(items))
    lines = code.rstrip('\n').split('\n')
    return ('\n' + indent).join(lines)


def _parse(code, statement):
    if statement:
        return cst.parse_statement(code)
    try:
        return cst.parse_expression(code)
    except cst.ParserSyntaxError:
        return cst.parse_statement(code)


def template_code(node):
    return _code(node).strip()


def variables_of(text):
    return list(dict.fromkeys(_PLACEHOLDER.findall(text)))


def template(text, variables=None, *, statement=False):
    variables = variables or {}

    def substitute(found):
        quote, quoted, name = found.groups()
        if quoted:
            value = variables.get(quoted)
            inner = unwrap(value)
            if isinstance(inner, cst.Arg):
                inner = inner.value
            if isinstance(inner, cst.SimpleString):
                return _code(value)
            return found[0] if value is None else f'{quote}{_code(value)}{quote}'
        if name not in variables:
            return found[0]
        value = variables[name]
        line = text[text.rfind('\n', 0, found.start()) + 1 : found.start()]
        if _is_block(value) and not line.strip():
            return _block(value, line)
        return _code(value)

    node = _parse(_SUBSTITUTION.sub(substitute, text), statement)
    return Draft(node, Table(None))
