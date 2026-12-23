from splin import template
from splin.operator import (
    extract,
    get_binding,
    get_property,
    insert_after,
    is_simple,
    module_cache,
    references,
    remove,
    replace_with,
)
from splin.operator import traverse as walk
from splin.types import isAttribute, isCall, isImport, isImportFrom, isImportStar, type_of

CALL = '__a(__args)'


def _import_statements(path):
    found = []
    walk(path.scope.get_program_parent().path, {'ImportFrom': found.append, 'Import': found.append})
    return found


def _module_of(statement):
    node = statement.node
    if node.relative or isImportStar(node.names):
        return ''
    return extract(node.module)


def local_name(alias):
    return alias.asname.name.value if alias.asname else extract(alias.name)


def _bound(statement):
    node = statement.node
    if isImport(node):
        for alias in node.names:
            name = extract(alias.name)
            head = name.split('.')[0]
            yield local_name(alias) if alias.asname else head, name if alias.asname else head
        return
    module = _module_of(statement)
    if not module:
        return
    for alias in node.names:
        yield local_name(alias), f'{module}.{extract(alias.name)}'


def imported(path):
    cache = module_cache(path)
    if 'imports' not in cache:
        cache['imports'] = {
            local: full
            for statement in _import_statements(path)
            for local, full in _bound(statement)
        }
    return cache['imports']


def uses(path, library):
    return any(f'{full}.'.startswith(f'{library}.') for full in imported(path).values())


def qualified(path, node):
    if not is_simple(node):
        return ''
    head, dot, rest = str(extract(node)).partition('.')
    full = imported(path).get(head)
    return f'{full}{dot}{rest}' if full else ''


def keyword_of(arg):
    return arg.keyword.value if arg.keyword else ''


def can_rename(args, table):
    return any(
        keyword_of(arg) in table and not get_property(args, table[keyword_of(arg)]) for arg in args
    )


def rename_keywords(args, table):
    for arg in args:
        new = table.get(keyword_of(arg))
        if new and not get_property(args, new):
            arg.keyword = template(new)


def keyword_arg(text, variables=None, comma=None):
    arg = template(f'f({text})', variables).args[0]
    if comma is not None:
        arg.comma = comma
    return arg


def replace_args(args, moved, text, variables=None):
    first, last = moved[0], moved[-1]
    comma = args[-1].comma if last == args[-1] else last.comma
    new = keyword_arg(text, variables, comma)
    return [new if arg == first else arg for arg in args if arg == first or arg not in moved]


def _new_alias(name):
    return template(f'from x import {name}', statement=True).body[0].names[0]


def _is_visible(statement, path):
    block = statement.parent.parent.node
    return bool(path.find(lambda found: found.node == block))


def _find_from(path, module):
    return next(
        (
            statement
            for statement in _import_statements(path)
            if isImportFrom(statement.node)
            and _module_of(statement) == module
            and _is_visible(statement, path)
        ),
        None,
    )


def add_import(path, module, *names):
    found = _find_from(path, module)
    if not found:
        statement = template(f'from {module} import {", ".join(names)}', statement=True)
        insert_after(path.parent, statement)
        return
    present = list(found.node.names)
    bound = [local_name(alias) for alias in present]
    added = [_new_alias(text) for text in names if text.split()[-1] not in bound]
    if added:
        found.node.names = [*present, *added]


def rename_usages(path, old, new):
    def visit(use):
        parent = use.parent.node
        kind = type_of(parent)
        if kind == 'ImportAlias' or (kind == 'Attribute' and parent.attr == use.node):
            return
        if kind == 'Arg' and parent.keyword == use.node:
            return
        if use.node.value == old:
            use.node.value = new

    walk(path.scope.get_program_parent().path, {'Name': visit})


def _moves(path, table):
    module = _module_of(path)
    if not module:
        return {}
    return {
        extract(alias.name): table[module, extract(alias.name)]
        for alias in path.node.names
        if (module, extract(alias.name)) in table
    }


def move_imports(path, table, extra=()):
    moves = _moves(path, table)
    aliases = list(path.node.names)
    module = _module_of(path)
    moved, kept = [], []
    for alias in aliases:
        (moved if extract(alias.name) in moves else kept).append(alias)
    targets = {target for target, _ in moves.values()}
    for alias in moved:
        name = extract(alias.name)
        if not alias.asname and moves[name][1] != name:
            rename_usages(path, name, moves[name][1])
    if len(targets) == 1 and (targets == {module} or not kept):
        target = targets.pop()
        for alias in moved:
            alias.name = template(moves[extract(alias.name)][1])
        path.node.module = template(target)
        bound = imported(path)
        added = [_new_alias(name) for _, name in extra if name not in bound]
        if added:
            path.node.names = [*aliases, *added]
        return
    kept[-1].comma = aliases[-1].comma
    path.node.names = kept
    grouped = {}
    for alias in moved:
        target, new = moves[extract(alias.name)]
        asname = f' as {alias.asname.name.value}' if alias.asname else ''
        grouped.setdefault(target, []).append(f'{new}{asname}')
    for target, name in extra:
        grouped.setdefault(target, []).append(name)
    for target, names in grouped.items():
        add_import(path, target, *names)


def _renamed_attribute(path, table):
    if not is_simple(path.node):
        return ''
    full = qualified(path, path.node)
    return next(
        (
            new
            for (module, name), (target, new) in table.items()
            if target == module and full == f'{module}.{name}'
        ),
        '',
    )


def mover(table):
    def include():
        return ['ImportFrom', 'Attribute']

    def is_moved(path):
        if isAttribute(path.node):
            return bool(_renamed_attribute(path, table))
        return bool(_moves(path, table))

    def fix(path):
        if isAttribute(path.node):
            path.node.attr = template(_renamed_attribute(path, table))
            return

        move_imports(path, table)

    return include, is_moved, fix


def builtin_aliases(table):
    def include():
        return ['ImportFrom', 'Attribute']

    def is_alias(path):
        if isAttribute(path.node):
            name = qualified(path, path.node)
            return name in table and _is_builtin(path, table[name])
        return bool(_aliases(path, table))

    def fix(path):
        if isAttribute(path.node):
            replace_with(path, template(table[qualified(path, path.node)]))
            return
        found = _aliases(path, table)
        kept = [alias for alias in path.node.names if alias not in found]
        if not kept:
            remove(path)
            return
        kept[-1].comma = path.node.names[-1].comma
        path.node.names = kept

    return include, is_alias, fix


def _is_builtin(path, name):
    return imported(path).get(name) == f'numpy.{name}' or not get_binding(path, name)


def _aliases(path, table):
    module = _module_of(path)
    return [
        alias
        for alias in (path.node.names if module else [])
        if not alias.asname and f'{module}.{extract(alias.name)}' in table
    ]


def renamed(path, node, new):
    head = str(extract(node)).partition('.')[0]
    full = imported(path).get(head)
    if not full or not f'{new}.'.startswith(f'{full}.'):
        return ''
    return f'{head}{new[len(full) :]}'


def call_mover(table, *, accept, rewrite, keeps_values=False):
    def include():
        return ['Call', 'ImportFrom']

    def is_moved(path):
        if isImportFrom(path.node):
            return bool(_movable(path, table, accept, keeps_values))
        func = path.node.func
        new = table.get(qualified(path, func))
        return bool(
            new and isAttribute(func) and renamed(path, func, new) and accept(path.node.args)
        )

    def fix(path):
        if isImportFrom(path.node):
            _move_calls(path, table, _movable(path, table, accept, keeps_values), rewrite)
            return
        old = qualified(path, path.node.func)
        path.node.func = template(renamed(path, path.node.func, table[old]))
        rewrite(path, old)

    return include, is_moved, fix


def _is_callee(use):
    return isCall(use.parent.node) and use.parent.node.func == use.node


def _movable(path, table, accept, keeps_values):
    module = _module_of(path)
    root = path.scope.get_program_parent().path
    found = {}
    for alias in path.node.names if module else []:
        old = f'{module}.{extract(alias.name)}'
        if old not in table:
            continue
        uses = references(root, local_name(alias))
        calls = [use.parent for use in uses if _is_callee(use)]
        if (keeps_values or len(calls) == len(uses)) and all(
            accept(call.node.args) for call in calls
        ):
            found[old] = calls
    return found


def _move_calls(path, table, found, rewrite):
    moves = {tuple(old.rsplit('.', 1)): tuple(table[old].rsplit('.', 1)) for old in found}
    move_imports(path, moves)
    for old, calls in found.items():
        for call in calls:
            rewrite(call, old)
