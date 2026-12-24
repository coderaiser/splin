import functools
import re

from splin import babel
from splin.babel.types import isName, isParam, isSimpleStatementLine, isSimpleString
from splin.operator.type_checker import createTypeChecker

__all__ = ['compare', 'compare_any', 'get_template_values', 'root_name']

_PLACEHOLDER = re.compile(r'__([A-Za-z]\w*)?')
_STRING = re.compile(r'__([A-Za-z]\w*(?<!__))?')
_LIST = re.compile(r'__(args|body|imports)(__\w+)?')
_LINKED = re.compile(r'__(args|imports)__\w+')
_TYPED = re.compile(r'__(identifier|bool|object|array|dict)(__\w+)?')
_BODY = '__body'
_WILDCARD = '__'
_CONSTANTS = ('True', 'False', 'None')
_KINDS = {
    'identifier': lambda kind, node: kind == 'Name' and node.value not in _CONSTANTS,
    'bool': lambda kind, node: kind == 'Name' and node.value in ('True', 'False'),
    'object': lambda kind, _node: kind == 'Dict',
    'dict': lambda kind, _node: kind == 'Dict',
    'array': lambda kind, _node: kind == 'List',
}
_ONE_LINE = ':one-line'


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


def _is_list_slot(name):
    return bool(name) and bool(_LIST.fullmatch(name))


def _item_slot(template):
    kind = babel.type_of(template)
    if kind == 'Element':
        name = _name(template.value)
    elif (kind == 'ImportAlias' and not template.asname) or (
        kind == 'Param' and not (template.star or template.default or template.annotation)
    ):
        name = _name(template.name)
    else:
        return None
    return name if _is_list_slot(name) else None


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
    return _item_slot(template)


def _code_of(items):
    return [babel.template_code(_value(item)) for item in items]


def _match_slot(nodes, slot, rest, values):
    linked = _LINKED.fullmatch(slot) and slot in values
    for index in range(len(nodes) + 1):
        if linked and _code_of(nodes[:index]) != _code_of(values[slot]):
            continue
        trial = {**values, slot: nodes[:index]}
        if _match_list(nodes[index:], rest, trial):
            values.update(trial)
            return True
    return False


def _match_list(nodes, compiled, values):
    if not compiled:
        return not nodes
    (slot, matcher), *rest = compiled
    if _is_list_slot(slot):
        return _match_slot(nodes, slot, rest, values)
    return bool(nodes) and matcher(nodes[0], values) and _match_list(nodes[1:], rest, values)


def _compile_list(templates):
    compiled = [(_slot(template), _compile(template)) for template in templates]

    def match(node, values):
        return isinstance(node, list) and _match_list(node, compiled, values)

    return match


def _value(node):
    kind = babel.type_of(node) if babel.is_node(node) else ''
    if kind == 'Element' or (kind == 'Arg' and not (node.keyword or node.star)):
        return node.value
    return node


def _is_kind(name, node):
    typed = _TYPED.fullmatch(name)
    if not typed:
        return True
    node = _value(node)
    return babel.is_node(node) and _KINDS[typed[1]](babel.type_of(node), node)


def _is_same(first, node):
    if not _PLACEHOLDER.search(babel.template_code(first)):
        return _compile(first)(node, {})
    return babel.template_code(first) == babel.template_code(node)


def _compile_slot(name):
    def match(node, values):
        if name == _WILDCARD:
            return True
        if not _is_kind(name, node):
            return False
        if name in values:
            return _is_same(_value(values[name]), _value(node))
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


def _compile_string_slot(name):
    def match(node, values):
        if not babel.is_node(node) or not isSimpleString(_value(node)):
            return False
        found = _value(node)
        if name == _WILDCARD:
            return True
        if name in values:
            return values[name].evaluated_value == found.evaluated_value
        values[name] = found
        return True

    return match


def _compile_string(template):
    value = template.evaluated_value
    if isinstance(value, str) and _STRING.fullmatch(value):
        return _compile_string_slot(value)
    kind = babel.type_of(template)
    value = template.evaluated_value

    def match(node, _values):
        return babel.is_node(node) and babel.type_of(node) == kind and node.evaluated_value == value

    return match


def _compile_block(template):
    block = _compile_node(template)
    lines = list(template.body)
    slot = _slot(lines[0]) if len(lines) == 1 else None
    if slot == _BODY:
        rest = None
    elif all(isSimpleStatementLine(line) for line in lines):
        rest = _compile_list([*line.body for line in lines])
    else:
        return block

    def match(node, values):
        is_suite = babel.is_node(node) and babel.type_of(node) == 'SimpleStatementSuite'
        if not is_suite or _ONE_LINE not in values:
            return block(node, values)
        if rest:
            return rest(node.body, values)
        values[slot] = babel.lines_of(node)
        return True

    return match


def _kinds_of(template):
    kind = babel.type_of(template)
    elements = template.elements if kind == 'Set' else []
    if len(elements) == 1 and _item_slot(elements[0]):
        return ('Set', 'Dict')
    return (kind,)


def _compile_node(template):
    kinds = _kinds_of(template)
    children = [(key, _compile(getattr(template, key))) for key in babel.keys(template)]

    def match(node, values):
        if not babel.is_node(node) or babel.type_of(node) not in kinds:
            return False
        return all(matcher(getattr(node, key), values) for key, matcher in children)

    return match


_COMPILERS = {'IndentedBlock': _compile_block}


def _compile(template):
    if isinstance(template, list):
        return _compile_list(template)
    if not babel.is_node(template):
        return lambda node, _values: node == template
    slot = _slot(template)
    if slot and isParam(template) and not _is_list_slot(slot):
        return _compile_star(slot, template.star)
    if slot:
        return _compile_slot(slot)
    if isSimpleString(template):
        return _compile_string(template)
    compile_kind = _COMPILERS.get(babel.type_of(template), _compile_node)
    return compile_kind(template)


@functools.cache
def _matcher(template):
    return _compile(_parse(template))


def root_name(template):
    return babel.type_of(_parse(template))


def get_template_values(node, template, *, one_line=False):
    values = {_ONE_LINE: True} if one_line else {}
    if isinstance(node, str):
        node = _parse(node)
    if not _matcher(template)(getattr(node, 'node', node), values):
        return None
    values.pop(_ONE_LINE, None)
    return values


def compare(node, template):
    return get_template_values(node, template) is not None


def compare_any(node, templates):
    return any(compare(node, template) for template in templates)
