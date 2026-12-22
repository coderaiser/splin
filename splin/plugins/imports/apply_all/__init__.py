from splin import template
from splin.operator import template_variables
from splin.types import (
    is_assign,
    is_import_from,
    is_import_star,
    is_name,
    is_simple_statement_line,
    is_simple_string,
    is_tuple,
    type_of,
)

LISTS = ('List', 'Tuple')


def report():
    return "Add public names to '__all__'"


def _is_alias_of_itself(alias):
    name, asname = alias.name, alias.asname
    return bool(asname) and is_name(name) and name.value == asname.name.value


def _is_own(small):
    """An import of a name of this package, so it is there for the users."""
    kind = type_of(small)
    if kind not in ('Import', 'ImportFrom') or is_import_star(small.names):
        return False
    relative = kind == 'ImportFrom' and bool(small.relative)
    return relative or any(_is_alias_of_itself(alias) for alias in small.names)


def _smalls(statements):
    """Statements of the module, also inside of 'if' and 'try'."""
    for statement in statements:
        kind = type_of(statement)
        if kind == 'SimpleStatementLine':
            yield from statement.body
        elif kind in ('FunctionDef', 'ClassDef'):
            yield statement
        elif kind in ('If', 'Try'):
            yield from _smalls(statement.body.body)


def _targets(small):
    kind = type_of(small)
    if kind in ('FunctionDef', 'ClassDef'):
        return [small.name]
    if kind == 'Assign':
        return [item.target for item in small.targets]
    if kind == 'AnnAssign':
        return [small.target]
    if kind in ('Import', 'ImportFrom'):
        relative = kind == 'ImportFrom' and bool(small.relative)
        return [
            alias.asname.name if alias.asname else alias.name
            for alias in small.names
            if relative or _is_alias_of_itself(alias)
        ]
    return []


def _public(smalls):
    names = [
        target.value
        for small in smalls
        for target in _targets(small)
        if is_name(target) and not target.value.startswith('_')
    ]
    return list(dict.fromkeys(names))


def _is_all(small):
    if not is_assign(small):
        return False
    target = small.targets[0].target
    return is_name(target) and target.value == '__all__'


def _listed(smalls):
    """Names of '__all__', or None when it is not a plain list of strings."""
    found = [small for small in smalls if _is_all(small)]
    if not found:
        return []
    value = found[0].value
    if type_of(value) not in LISTS:
        return None
    items = [element.value for element in value.elements]
    if not all(is_simple_string(item) for item in items):
        return None
    return [item.value[1:-1] for item in items]


def _missing(module):
    smalls = list(_smalls(module.body))
    listed = _listed(smalls)
    star = any(is_import_from(small) and is_import_star(small.names) for small in smalls)
    if listed is None or star or not any(_is_own(small) for small in smalls):
        return None
    missing = [name for name in _public(smalls) if name not in listed]
    return (listed + missing) if missing else None


def traverse(*, push):
    def module(path):
        if _missing(path.node) is not None:
            push(path)

    return {'Module': module}


def _drop_aliases(smalls):
    for small in smalls:
        if type_of(small) in ('Import', 'ImportFrom') and not is_import_star(small.names):
            for alias in small.names:
                if _is_alias_of_itself(alias):
                    alias.asname = None


def _name(value):
    node = template('x')
    node.value = value
    return node


def _statement(names, brackets):
    """'__all__' and names like '__version__' look like variables of a template."""
    items = ''.join(f'    {name!r},\n' for name in names)
    text = f'__all__ = {brackets[0]}\n{items}{brackets[1]}\n'
    variables = {found: _name(found) for found in template_variables(text)}
    return template(text, variables, statement=True)


def _is_all_line(line):
    return is_simple_statement_line(line) and _is_all(line.body[0])


def _blank_lines():
    block = template('if x:\n    pass\n\n\n    pass\n', statement=True).body
    return block.body[1].leading_lines


def fix(path):
    module = path.node
    names = _missing(module)
    _drop_aliases(list(_smalls(module.body)))
    found = [line for line in module.body if _is_all_line(line)]
    returns_tuple = found and is_tuple(found[0].body[0].value)
    statement = _statement(names, '()' if returns_tuple else '[]')
    for line in found:
        line.body[0].value = statement.body[0].value
        return
    statement.leading_lines = _blank_lines()
    module.body = [*module.body, statement]
