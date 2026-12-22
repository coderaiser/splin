from splin.operator import compare, get_binding
from splin.types import is_float, is_integer, is_name, type_of

KINDS = {
    ('__a > __b', '__a = __b'): 'min',
    ('__a < __b', '__a = __b'): 'max',
    ('__b > __a', '__a = __b'): 'max',
    ('__b < __a', '__a = __b'): 'min',
}


def _is_plain(node):
    return is_name(node) or is_integer(node) or is_float(node)


def _guard(kind):
    def guard(variables, path):
        is_plain = is_name(variables['__a']) and _is_plain(variables['__b'])
        is_elif = type_of(path.parent.node) == 'If'
        return is_plain and not is_elif and not get_binding(path, kind)

    return guard


def _from(test, body):
    return f'if {test}:\n    {body}\n'


def report(path):
    kind = next(kind for key, kind in KINDS.items() if compare(path.node, _from(*key)))
    return f"Use '{kind}()' instead of the condition"


def match():
    return {_from(*key): _guard(kind) for key, kind in KINDS.items()}


def replace():
    return {_from(*key): f'__a = {kind}(__a, __b)' for key, kind in KINDS.items()}
