from splin.operator import replace_with
from splin.plugins._test_context import is_test
from splin.types import isCall, isName, isNot, type_of

BOOLEAN = ('Is', 'IsNot', 'In', 'NotIn')
LITERALS = {'str': 'SimpleString', 'int': 'Integer', 'float': 'Float'}
COPIES = ('bool', 'float', 'int', 'list', 'set', 'str', 'tuple', 'dict', 'frozenset')


def report(path):
    return f"Remove useless '{path.node.func.value}()'"


def include():
    return ['Call']


def filter(path):
    node = path.node
    value = _argument(node)
    if value is None or node.func.value not in COPIES:
        return False
    name = node.func.value
    if type_of(value) == LITERALS.get(name):
        return True
    if isCall(value) and isName(value.func) and value.func.value == name:
        return name != 'dict'
    return name == 'bool' and (_is_boolean(value) or is_test(path))


def fix(path):
    replace_with(path, _argument(path.node))


def _argument(node):
    if not isName(node.func) or len(node.args) != 1:
        return None
    arg = node.args[0]
    return None if arg.keyword or arg.star else arg.value


def _is_boolean(value):
    kind = type_of(value)
    if kind == 'UnaryOperation':
        return isNot(value.operator)
    if kind == 'Comparison':
        return all(type_of(item.operator) in BOOLEAN for item in value.comparisons)
    return False
