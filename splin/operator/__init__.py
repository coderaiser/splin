import re
from types import SimpleNamespace
from weakref import WeakKeyDictionary

from splin import babel
from splin.babel import get_binding, get_binding_path, rename
from splin.babel.types import (
    isAttribute,
    isAugAssign,
    isExpr,
    isImportFrom,
    isModule,
    isSimpleStatementLine,
    isSimpleString,
)
from splin.operator.compare import compare, compare_any, get_template_values, root_name
from splin.operator.type_checker import createTypeChecker, is_type_exists
from splin.operator.type_checker.when_tests_ends import when_tests_ends

__all__ = [
    'add_args',
    'bind',
    'compare',
    'compare_any',
    'contains',
    'createTypeChecker',
    'declare',
    'extract',
    'get_binding',
    'get_binding_path',
    'get_path_after_imports',
    'get_property',
    'get_template_values',
    'insert_after',
    'insert_before',
    'is_identical',
    'is_quoted',
    'is_referenced',
    'is_simple',
    'is_type_exists',
    'module_cache',
    'references',
    'remove',
    'rename',
    'replace_with',
    'replace_with_multiple',
    'scope_of',
    'set_literal_value',
    'syntax_error',
    'syntax_message',
    'template_variables',
    'traverse',
    'uses_unbound',
    'when_tests_ends',
]


_LITERALS = ('Float', 'Integer', 'SimpleString')


_DETAILS = re.compile(r' at byte range .*$')


def traverse(path, visitors):
    for bound in bind(visitors):
        babel.traverse(path.node, bound)


_BINDERS = {
    'AnnAssign': 'target',
    'AsName': 'name',
    'AssignTarget': 'target',
    'AugAssign': 'target',
    'ClassDef': 'name',
    'CompFor': 'target',
    'For': 'target',
    'FunctionDef': 'name',
    'ImportAlias': 'name',
    'NamedExpr': 'target',
    'Param': 'name',
}
_NOT_READS = {'Arg': 'keyword', 'Attribute': 'attr'}
_PARTS = ('Element', 'List', 'StarredElement', 'Tuple')


_SCOPES = ('ClassDef', 'FunctionDef', 'Module')


_BOUND = WeakKeyDictionary()


_DECLARED = WeakKeyDictionary()


def declare(declarations):
    return SimpleNamespace(
        report=_declare_report,
        traverse=_declare_traverse(declarations),
        fix=_declare_fix(declarations),
    )


def remove(path):
    line = path.parent
    if line is not None and isSimpleStatementLine(line.node) and [path.node] == line.node.body:
        return line.remove()
    return path.remove()


def contains(path, items):
    found = []
    visitors = {}
    for item in items:
        if item.isidentifier():
            visitors[item] = found.append
            continue

        def visit(use, item=item):
            if compare(use, item):
                found.append(use)

        visitors[root_name(item)] = visit
    traverse(path, visitors)
    return bool(found)


def get_property(args, name):
    return next((arg for arg in args if arg.keyword and arg.keyword.value == name), None)


def set_literal_value(path, value):
    node = path.node
    replace_with(path, babel.template(f'{node.prefix}{node.quote}{value}{node.quote}'))


def module_cache(path):
    return babel.table_of(path.node).cache


def is_simple(node):
    node = getattr(node, 'node', node)
    kind = babel.type_of(node)
    if kind == 'Attribute':
        return is_simple(node.value)
    return kind == 'Name' or kind in _LITERALS


def extract(node):
    node = getattr(node, 'node', node)
    kind = babel.type_of(node)
    if kind == 'Name':
        return node.value
    if kind == 'Attribute':
        return f'{extract(node.value)}.{node.attr.value}'
    if kind in _LITERALS:
        return node.evaluated_value
    if kind in ('List', 'Tuple'):
        return ','.join(str(extract(element.value)) for element in node.elements)
    message = f"'operator.extract(node)' can't read {kind}"
    raise TypeError(message)


def replace_with_multiple(path, nodes):
    holder, statements, index = _place(path)
    if nodes:
        is_top = not index and isModule(holder)
        nodes[0].leading_lines = [] if is_top else path.node.leading_lines
    body = [*statements[:index], *nodes, *statements[index + 1 :]]
    holder.body = body or [babel.template('pass', statement=True)]


def _is_import_head(statement):
    """A docstring or an import."""
    if not isSimpleStatementLine(statement):
        return False
    small = statement.body[0]
    if babel.type_of(small).removeprefix('Lazy') in ('Import', 'ImportFrom'):
        return True
    return isExpr(small) and isSimpleString(small.value)


def get_path_after_imports(body):
    index = 0
    while index < len(body) - 1 and _is_import_head(body[index]):
        index += 1
    return body[index]


def is_identical(one, other):
    return babel.is_identical(one, other)


def replace_with(path, node):
    return path.replace_with(node)


def syntax_error(source):
    try:
        babel.parse(source)
    except babel.ParseError as error:
        return f'{syntax_message(error)} ({error.raw_line}:{error.raw_column})'
    return None


def syntax_message(error):
    return _DETAILS.sub('', error.message.removeprefix('parser error: '))


def template_variables(text):
    return babel.variables_of(text)


def _blank_lines(count):
    block = babel.parse('if x:\n    pass' + '\n' * (count + 1) + '    pass\n').body[0].body
    return block.body[1].leading_lines


def _place(path):
    holder = path.parent.node
    if not isinstance(holder.body, list):
        holder = holder.body
    statements = holder.body
    index = next(i for i, statement in enumerate(statements) if statement == path.node)
    return holder, statements, index


def _spacing(holder, path, node):
    if isSimpleStatementLine(node) and isSimpleStatementLine(path.node):
        return []
    return _blank_lines(2 if isModule(holder) else 1)


def insert_before(path, node):
    """The comments above 'path' stay with 'path'."""
    holder, statements, index = _place(path)
    spacing = _spacing(holder, path, node)
    if spacing:
        lines = list(path.node.leading_lines)
        blank = 0
        while blank < len(lines) and not lines[blank].comment:
            blank += 1
        node.leading_lines = spacing if index else lines[:blank]
        path.node.leading_lines = [*spacing, *lines[blank:]]
    else:
        node.leading_lines = []
    holder.body = [*statements[:index], node, *statements[index:]]


def insert_after(path, node):
    holder, statements, index = _place(path)
    spacing = _spacing(holder, path, node)
    if spacing:
        node.leading_lines = spacing
    holder.body = [*statements[: index + 1], node, *statements[index + 1 :]]


def _when(key, visitor):
    def visit(path):
        if compare(path.node, key):
            visitor(path)

    return visit


def _bind_one(key, visitor):
    if key.isidentifier():
        return {key: visitor}
    if callable(visitor):
        return {root_name(key): _when(key, visitor)}
    return {root_name(key): {phase: _when(key, one) for phase, one in visitor.items()}}


def bind(visitors):
    return [_bind_one(key, visitor) for key, visitor in visitors.items()]


def _add_positional(params, names):
    missing = names[len(params.params) :]
    if not missing:
        return False
    added = babel.template(f'lambda {", ".join(missing)}: 0').params.params
    params.params = [*params.params, *added]
    return True


def _add_keyword_only(params, names):
    present = [param.name.value for param in params.kwonly_params]
    missing = [name for name in names if name not in present]
    if not missing:
        return False
    added = babel.template(f'lambda *, {", ".join(missing)}: 0').params
    if babel.type_of(params.star_arg) == 'MaybeSentinel':
        params.star_arg = added.star_arg
    params.kwonly_params = [*params.kwonly_params, *added.kwonly_params]
    return True


def add_args(path, names, *, keyword_only=False):
    params = path.node.params
    if keyword_only:
        return _add_keyword_only(params, names)
    return _add_positional(params, names)


def _is_field(found, field):
    return found.parent.get(field).node == found.node


def _import_role(found):
    top = found
    while isAttribute(top.parent.node) and _is_field(top, 'value'):
        top = top.parent
    kind = babel.type_of(top.parent.node)
    if kind == 'ImportAlias' and _is_field(top, 'name'):
        return 'bind'
    if kind == 'ImportFrom' and _is_field(top, 'module'):
        return ''
    return None


def _unpacked(found):
    """The whole target, when the name is a part of 'a, (b, *c)'."""
    while babel.type_of(found.parent.node) in _PARTS:
        found = found.parent
    return found


def _role(found, name):
    return _role_of(found) if found.node.value == name else ''


def _role_of(found):
    imported = _import_role(found)
    if imported is not None:
        return imported
    kind = babel.type_of(found.parent.node)
    if kind in _NOT_READS and _is_field(found, _NOT_READS[kind]):
        return ''
    top = _unpacked(found)
    kind = babel.type_of(top.parent.node)
    if kind in _BINDERS and _is_field(top, _BINDERS[kind]):
        return 'bind'
    return 'read'


def uses_unbound(path, name):
    roles = []
    traverse(path, {'Name': lambda found: roles.append(_role(found, name))})
    return 'read' in roles and 'bind' not in roles


def _is_read(found):
    role = _role_of(found)
    return role == 'read' or (role == 'bind' and isAugAssign(found.parent.node))


def _reads(path):
    cache = babel.table_of(path.node).reads
    if path.node not in cache:
        found = {}

        def visit(use):
            if _is_read(use):
                found.setdefault(use.node.value, []).append(use)

        traverse(path, {'Name': visit})
        cache[path.node] = found
    return cache[path.node]


def references(path, name):
    return list(_reads(path).get(name, []))


def is_referenced(path, name):
    return name in _reads(path)


def is_quoted(path, name):
    word = re.compile(rf'\b{re.escape(name)}\b')
    found = []
    traverse(
        path, {'SimpleString': lambda string: found.append(bool(word.search(string.node.value)))}
    )
    return any(found)


def scope_of(path):
    found = path
    while babel.type_of(found.node) not in _SCOPES:
        found = found.parent
    return found


def _root(path):
    found = path
    while not isModule(found.node):
        found = found.parent
    return found


def _bound_names(module):
    table = babel.table_of(module.node)
    if table not in _BOUND:
        names = set()

        def visit(found):
            if _role_of(found) == 'bind':
                names.add(found.node.value)

        babel.traverse(module.node, {'Name': visit})
        _BOUND[table] = names
    return _BOUND[table]


def _is_bound(module, name):
    return name in _bound_names(module)


def _declare_report(path):
    return f"Declare '{path.node.value}', it referenced but not defined"


def _declare_traverse(declarations):
    def traverse(*, push):
        def visit(path):
            name = path.node.value
            is_reference = name in declarations and _role(path, name) == 'read'
            if is_reference and not _is_bound(_root(path), name):
                push(path)

        return {'Name': visit}

    return traverse


def _is_head(statement):
    """The docstring and the imports from '__future__' stay the first."""
    if not isSimpleStatementLine(statement):
        return False
    small = statement.body[0]
    if isImportFrom(small):
        return getattr(small.module, 'value', None) == '__future__'
    return isExpr(small) and isSimpleString(small.value)


def _declare_fix(declarations):
    def fix(path):
        name = path.node.value
        module = _root(path)
        seen = _DECLARED.setdefault(babel.table_of(module.node), set())
        if name in seen:
            return
        seen.add(name)
        statement = babel.template(declarations[name], statement=True)
        body = list(module.node.body)
        index = 0
        while index < len(body) and _is_head(body[index]):
            index += 1
        module.node.body = [*body[:index], statement, *body[index:]]

    return fix
