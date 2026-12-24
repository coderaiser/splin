import re
from dataclasses import dataclass, replace
from itertools import takewhile

from splin.operator import createTypeChecker, extract, get_binding, is_type_exists
from splin.types import (
    isAssign,
    isAttribute,
    isBooleanOperation,
    isCall,
    isClassDef,
    isComparison,
    isElement,
    isEqual,
    isFunctionDef,
    isIf,
    isImport,
    isImportFrom,
    isIndentedBlock,
    isInteger,
    isName,
    isNotEqual,
    isOr,
    isReturn,
    isSimpleStatementLine,
    isSimpleString,
    isSubscript,
    isTuple,
    type_of,
)

__all__ = ['routes_of']


_PREDICATE = re.compile(r'^_*(is|has)(_|[A-Z])')


_NODE_MODULES = ('ast', 'cst', 'libcst')


_LITERALS = ('Integer', 'Float', 'SimpleString')


_SIGNS = {
    'Equal': '=',
    'NotEqual': '!=',
    'GreaterThan': '>',
    'LessThan': '<',
    'GreaterThanEqual': '>=',
    'LessThanEqual': '<=',
}


_INVERTED = {'=': '!=', '!=': '='}


_OPPOSITE = {'or': 'and', 'and': 'or'}


_ISINSTANCE_ARGS = 2


_TEXT_TYPES = ('Name', 'SimpleString', 'Integer', 'Float')


_PATHS = ('parent', 'parentPath')


_SHORTEST = 2


@dataclass(frozen=True)
class Check:
    kind: str
    selector: str
    target: str = ''
    negated: bool = False
    value: str = ''


@dataclass(frozen=True)
class Group:
    logical: str
    items: list


@dataclass
class Context:
    path: object
    name: str
    earlier: set
    roots: dict
    paths: set
    root: str
    literals: dict


def routes_of(path, statement, name, params, body):
    root = _root_of(params)
    if root is None:
        return None
    earlier = _names_before(statement)
    context = Context(path, name, earlier, {root: []}, set(), root, {})
    if isIndentedBlock(body) or type_of(body) == 'SimpleStatementSuite':
        routes = _block(body.body, context)
    else:
        routes = _expression(body, context)
    if not routes or not any(route[0].startswith('+') for route in routes):
        return None
    return _format(routes)


def _root_of(params):
    others = (params.kwonly_params, params.posonly_params)
    if len(params.params) != 1 or any(others) or not isName(params.params[0].name):
        return None
    param = params.params[0]
    if param.default or type_of(params.star_arg) != 'MaybeSentinel' or params.star_kwarg:
        return None
    return param.name.value


def _names_before(statement):
    names = set()
    for line in takewhile(lambda line: line != statement.node, statement.parent.node.body):
        names.update(_names_of(line))
    return names


def _names_of(line):
    if isFunctionDef(line) or isClassDef(line):
        return [line.name.value]
    if not isSimpleStatementLine(line):
        return []
    names = []
    for small in line.body:
        if isAssign(small):
            names += [item.target.value for item in small.targets if isName(item.target)]
        if isImport(small) or (isImportFrom(small) and isinstance(small.names, list | tuple)):
            names += [(alias.asname or alias).name.value for alias in small.names]
    return names


def _is_available(name, context):
    return name in context.earlier or not get_binding(context.path, name)


def _format(routes):
    if all(len(route) == 1 for route in routes):
        return [repr(route[0]) for route in routes]
    return [_tuple(route) for route in routes]


def _tuple(route):
    first, *rest = route
    if not rest:
        return f'({first!r},)'
    return f'({", ".join([repr(first), *rest])})'


def _expression(node, context):
    if not isBooleanOperation(node):
        return None
    return _returned(node, context)


def _small(line):
    if not isSimpleStatementLine(line):
        return line
    return line.body[0] if len(line.body) == 1 else None


def _block(lines, context):
    routes = []
    branches = 0
    *rest, last = map(_small, lines)
    for statement in rest:
        if statement and isAssign(statement):
            if not _add_alias(statement, context):
                return None
            continue
        branch = _branch(statement, context) if statement else None
        if branch is None:
            return None
        branches += 1
        routes += branch
    if not last or not isReturn(last) or not last.value:
        return None
    returned = _returned(last.value, context)
    is_single = not branches and returned is not None and len(returned) < _SHORTEST
    if returned is None or (is_single and not _is_type(last.value, context)):
        return None
    return routes + returned


def _is_type(node, context):
    tree = _parse(node, context)
    return isinstance(tree, Check) and tree.kind == 'type'


def _is_boolean_literal(node):
    return isName(node) and node.value in ('True', 'False')


def _branch(statement, context):
    if not isIf(statement) or statement.orelse:
        return None
    lines = statement.body.body
    if len(lines) != 1:
        return None
    returned = _small(lines[0])
    if not returned or not isReturn(returned) or not returned.value:
        return None
    if not _is_boolean_literal(returned.value):
        return None
    sign = '+' if returned.value.value == 'True' else '-'
    return _chain(sign, _parse(statement.test, context))


def _returned(node, context):
    if _is_boolean_literal(node):
        return [['+: -> +']] if node.value == 'True' else []
    if not _is_boolean(node, context):
        return None
    return _flatten(_parse(node, context))


def _is_boolean(node, context):
    if isBooleanOperation(node):
        return _is_boolean(node.left, context) and _is_boolean(node.right, context)
    if isAttribute(node) or isSubscript(node):
        return bool(_PREDICATE.match(context.name))
    if isCall(node) and isName(node.func):
        name = node.func.value
        return name in ('bool', 'isinstance') or bool(_PREDICATE.match(name))
    return isComparison(node) or _is_negation(node)


_is_negation = createTypeChecker(
    [
        '-: -> !UnaryOperation',
        '+: operator -> Not',
    ]
)


def _flatten(tree):
    if tree is None:
        return None
    if isinstance(tree, Check):
        return [_route('+', tree)]
    *head, last = tree.items
    if tree.logical == 'or':
        chains = [_chain('+', item) for item in head]
    else:
        chains = [_chain('-', _negate(item)) for item in head]
    tail = _flatten(last)
    if tail is None or None in chains:
        return None
    return [*[*chain for chain in chains], *tail]


def _chain(sign, tree):
    if tree is None:
        return None
    if isinstance(tree, Check):
        return [_route(sign, tree)]
    if tree.logical != 'or':
        return None
    chains = [_chain(sign, item) for item in tree.items]
    if None in chains:
        return None
    return [*chain for chain in chains]


def _negate(tree):
    if tree is None:
        return None
    if isinstance(tree, Group):
        items = [_negate(item) for item in tree.items]
        return None if None in items else _group(_OPPOSITE[tree.logical], items)
    if tree.kind != 'comparison':
        return replace(tree, negated=not tree.negated)
    if tree.target not in _INVERTED:
        return None
    return replace(tree, target=_INVERTED[tree.target])


def _group(logical, items):
    flat = []
    for item in items:
        if isinstance(item, Group) and item.logical == logical:
            flat += item.items
            continue
        flat.append(item)
    return Group(logical, flat)


def _command(sign, selector, tail):
    command = ' '.join(part for part in (selector, tail) if part)
    return f'{sign}: {command}' if command else sign


def _route(sign, check):
    mark = '!' if check.negated else ''
    if check.kind == 'truthy':
        return [_command(sign, check.selector, f'-> {"-" if check.negated else "+"}')]
    if check.kind == 'type':
        return [_command(sign, check.selector, f'-> {mark}{check.target}')]
    if check.kind == 'comparison':
        return [_command(sign, check.selector, ''), repr(check.target), check.value]
    tail = '-> !' if check.negated else ('->' if check.selector else '')
    return [_command(sign, check.selector, tail), check.target]


def _parse(node, context):
    if isBooleanOperation(node):
        return _parse_operation(node, context)
    if _is_negation(node):
        return _negate(_parse(node.expression, context))
    if isComparison(node):
        return _parse_comparison(node, context)
    if isCall(node) and not _is_length(node):
        return _parse_call(node, context)
    selector = _selector(node, context)
    return None if selector is None else Check('truthy', selector)


def _parse_operation(node, context):
    left = _parse(node.left, context)
    right = _parse(node.right, context)
    if left is None or right is None:
        return None
    logical = 'or' if isOr(node.operator) else 'and'
    if logical == 'and' and _is_guard(left, right):
        return right
    return _group(logical, [left, right])


def _is_plain_truthy(check):
    return isinstance(check, Check) and check.kind == 'truthy' and not check.negated


def _is_guard(guard, checked):
    if not _is_plain_truthy(guard) or not _is_plain_truthy(checked):
        return False
    return checked.selector.startswith(f'{guard.selector}.')


_is_length = createTypeChecker(
    [
        ('-: -> !Call',),
        ('-: func -> !Name',),
        ('-: func.value', '!=', 'len'),
        ('+: args.length', '=', 1),
    ]
)


def _literal(node):
    if type_of(node) in _LITERALS:
        return repr(extract(node))
    return node.value if _is_boolean_literal(node) else None


def _parse_comparison(node, context):
    if len(node.comparisons) != 1:
        return None
    left = node.left
    target = node.comparisons[0]
    if isCall(left) and isName(left.func) and left.func.value == 'type_of':
        return _parse_type_of(left, target, context)
    sign = _SIGNS.get(type_of(target.operator))
    value = _literal(target.comparator)
    selector = _selector(left, context)
    if not sign or value is None or not selector:
        return None
    return Check('comparison', selector, sign, value=value)


def _types(selector, names, negated=False):
    checks = [Check('type', selector, name, negated) for name in names]
    if len(checks) == 1:
        return checks[0]
    return Group('and' if negated else 'or', checks)


def _parse_type_of(call, target, context):
    if len(call.args) != 1:
        return None
    selector = _selector(call.args[0].value, context, allow_path=True)
    operator = target.operator
    negated = bool(isNotEqual(operator)) or type_of(operator) == 'NotIn'
    if isEqual(operator) or isNotEqual(operator):
        items = [target.comparator]
    elif type_of(operator) in ('In', 'NotIn') and isTuple(target.comparator):
        items = [element.value for element in target.comparator.elements]
    else:
        return None
    if selector is None or not items or not all(map(_is_type_string, items)):
        return None
    return _types(selector, [item.evaluated_value for item in items], negated)


_is_type_string = createTypeChecker(
    [
        ('-: -> !SimpleString',),
        ('+: evaluated_value ->', is_type_exists),
    ]
)


def _parse_call(node, context):
    if not isName(node.func) or any(arg.star for arg in node.args):
        return None
    name = node.func.value
    args = [arg.value for arg in node.args if not arg.keyword]
    fields = [arg for arg in node.args if arg.keyword]
    if name in context.roots or name == context.name or not args:
        return None
    if fields:
        return _parse_fields(name, args, fields, context)
    return _parse_plain_call(name, args, context)


def _parse_plain_call(name, args, context):
    if name == 'isinstance':
        return _parse_instance(args, context)
    if len(args) != 1:
        return None
    if name == 'bool':
        return _parse(args[0], context)
    return _parse_predicate(name, args[0], context)


def _parse_predicate(name, arg, context):
    kind = name.removeprefix('is')
    binding = get_binding(context.path, name)
    is_type_check = kind != name and is_type_exists(kind)
    if is_type_check and (not binding or binding.kind == 'module'):
        selector = _selector(arg, context, allow_path=True)
        return None if selector is None else Check('type', selector, kind)
    selector = _selector(arg, context)
    if selector is None or not _is_available(name, context):
        return None
    return Check('reference', selector, name)


def _parse_fields(name, args, fields, context):
    if len(args) != 1 or len(fields) != 1 or fields[0].keyword.value != 'value':
        return None
    check = _parse_predicate(name, args[0], context)
    text = _text(fields[0].value, context)
    if check is None or check.kind != 'type' or check.target not in _TEXT_TYPES or text is None:
        return None
    selector = _field_selector(args[0], check.selector, context)
    return _group('and', [check, Check('comparison', selector, '=', value=repr(text))])


def _text(node, context):
    if isSimpleString(node):
        return node.evaluated_value
    return context.literals.get(node.value) if isName(node) else None


def _is_path_node(node, selector, context):
    if isName(node) and node.value in context.paths:
        return False
    if not selector:
        return context.root == 'path' or context.root.endswith('_path')
    return selector.split('.')[-1] in _PATHS


def _field_selector(node, selector, context):
    inner = ['node'] if _is_path_node(node, selector, context) else []
    return '.'.join(part for part in (selector, *inner, 'value') if part)


def _type_name(node):
    if not isAttribute(node) or not isName(node.value) or node.value.value not in _NODE_MODULES:
        return None
    name = node.attr.value
    return name if is_type_exists(name) else None


def _parse_instance(args, context):
    if len(args) != _ISINSTANCE_ARGS:
        return None
    target, kind = args
    selector = _selector(target, context, allow_path=True)
    kinds = [element.value for element in kind.elements] if isTuple(kind) else [kind]
    names = [_type_name(item) for item in kinds]
    if selector is None or not names or None in names:
        return None
    return _types(selector, names)


def _selector(node, context, *, allow_path=False):
    if _is_length(node):
        found = _segments(node.args[0].value, context)
        return None if found is None else '.'.join([*found, 'length'])
    if not allow_path and isName(node) and node.value in context.paths:
        return None
    found = _segments(node, context)
    return None if found is None else '.'.join(found)


def _is_index(node):
    if not isSubscript(node) or len(node.slice) != 1:
        return False
    value = getattr(node.slice[0].slice, 'value', None)
    return value is not None and bool(isInteger(value))


def _segments(node, context):
    parts = []
    while not isName(node):
        if isAttribute(node):
            parts.insert(0, node.attr.value)
        elif _is_index(node):
            parts.insert(0, str(extract(node.slice[0].slice.value)))
        else:
            return None
        node = node.value
    if node.value not in context.roots:
        return None
    if node.value in context.paths and parts:
        if parts[0] != 'node':
            return None
        del parts[0]
    return [*context.roots[node.value], *parts]


_is_path_get = createTypeChecker(
    [
        ('-: -> !Call',),
        ('-: func -> !Attribute',),
        ('-: func.attr.value', '!=', 'get'),
        ('-: args.length', '!=', 1),
        ('+: args.0.value -> SimpleString',),
    ]
)


def _add_path(name, call, context):
    base = call.func.value
    segments = _segments(base, context)
    if segments is None:
        return False
    keys = call.args[0].value.evaluated_value.split('.')
    node = [] if isName(base) and base.value in context.paths else ['node']
    context.paths.add(name)
    context.roots[name] = [*segments, *node, *keys]
    return True


def _set_alias(name, segments, context):
    context.paths.discard(name)
    context.roots[name] = segments


def _add_name(name, value, context):
    if isSimpleString(value):
        context.literals[name] = value.evaluated_value
        return True
    if _is_path_get(value):
        return _add_path(name, value, context)
    segments = None if _is_length(value) else _segments(value, context)
    if segments is None:
        return False
    is_path = isName(value) and value.value in context.paths
    _set_alias(name, segments, context)
    if is_path:
        context.paths.add(name)
    return True


def _is_names(node):
    if not isTuple(node):
        return False
    return all(isElement(item) and isName(item.value) for item in node.elements)


def _add_alias(statement, context):
    if len(statement.targets) != 1:
        return False
    target = statement.targets[0].target
    value = statement.value
    if isName(target):
        return _add_name(target.value, value, context)
    if not _is_names(target):
        return False
    return _add_unpacked([element.value.value for element in target.elements], value, context)


def _add_unpacked(names, value, context):
    if isTuple(value):
        values = [_segments(element.value, context) for element in value.elements]
    elif isName(value) and value.value in context.paths:
        return False
    else:
        segments = _segments(value, context)
        values = [None] if segments is None else [[*segments, str(i)] for i in range(len(names))]
    if len(values) != len(names) or None in values:
        return False
    for name, segments in zip(names, values, strict=True):
        _set_alias(name, segments, context)
    return True
