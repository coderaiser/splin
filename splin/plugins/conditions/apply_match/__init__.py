from splin import template
from splin.operator import replace_with
from splin.types import is_indented_block, is_integer, is_name, is_simple_string, type_of

BRANCHES = 3


def report():
    return "Use 'match' instead of 'if' chain"


def include():
    return ['If']


def _case(node):
    """'x' and '1' of 'if x == 1:'."""
    test = node.test
    if type_of(test) != 'Comparison' or len(test.comparisons) != 1 or not is_name(test.left):
        return None
    target = test.comparisons[0]
    value = target.comparator
    if type_of(target.operator) != 'Equal' or not (is_integer(value) or is_simple_string(value)):
        return None
    return (test.left.value, value) if is_indented_block(node.body) else None


def _chain(node):
    """The values with their bodies, and the body of 'else'."""
    cases, names = [], set()
    while node and type_of(node) == 'If':
        case = _case(node)
        if not case or (cases and node.leading_lines):
            return None
        names.add(case[0])
        cases.append((case[1], node.body.body))
        node = node.orelse
    if node and not is_indented_block(node.body):
        return None
    if len(names) != 1 or len(cases) < BRANCHES:
        return None
    return names.pop(), cases, node.body.body if node else None


def filter(path):
    return type_of(path.parent.node) != 'If' and bool(_chain(path.node))


def fix(path):
    name, cases, otherwise = _chain(path.node)
    variables = {}
    text = f'match {name}:\n'
    for index, (value, body) in enumerate(cases):
        variables |= {f'__v{index}': value, f'__b{index}': body}
        text += f'    case __v{index}:\n        __b{index}\n'
    if otherwise:
        variables['__e'] = otherwise
        text += '    case _:\n        __e\n'
    statement = template(text, variables, statement=True)
    statement.leading_lines = path.node.leading_lines
    replace_with(path, statement)
