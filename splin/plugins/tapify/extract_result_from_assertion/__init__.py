from splin import template
from splin.operator import compare, createTypeChecker, get_template_values
from splin.operator import traverse as _traverse
from splin.plugins.tapify._guards import is_collection, is_not_ok_sentinel
from splin.plugins.tapify._statements import expression_of
from splin.types import isSimpleString

CALLS = ('t.equal', 't.deep_equal', 'equal', 'deep_equal')


def report():
    return 'Extract result from assertion'


def traverse(*, push):
    def visit(block):
        names = _names(block)
        for index, statement in enumerate(block.node.body):
            if _plan(block, statement, names):
                push(block.get(f'body.{index}'))

    return {'IndentedBlock': visit, 'Module': visit}


def fix(path):
    block = path.parent
    variable, argument = _plan(block, path.node, _names(block))
    assignment = template(f'{variable} = __a', {'__a': argument}, statement=True)
    argument.value = template(variable)
    assignment = assignment.with_changes(leading_lines=path.node.leading_lines)
    path.node.leading_lines = []
    body = block.node.body
    index = body.index(path.node)
    block.node.body = [*body[:index], assignment, *body[index:]]


isResult = createTypeChecker(
    [
        '+: -> Call',
        '+: -> Attribute',
        '+: -> Subscript',
        '+: -> FormattedString',
    ]
)


def _plan(block, statement, names):
    expression = expression_of(statement)
    if expression is None:
        return None
    for call in CALLS:
        found = get_template_values(expression, f'{call}(__a, __b)')
        if found and is_not_ok_sentinel(found['__b']):
            continue
        if found and isResult(found['__a'].value) and 'result' not in names:
            return 'result', found['__a']
        if found and _is_expected(block, found) and 'expected' not in names:
            return 'expected', found['__b']
    return None


def _is_expected(block, found):
    if is_collection(found['__b']):
        return True
    if not isSimpleString(found['__b'].value):
        return False
    return compare(found['__a'].value, 'result') and _assigns_result(block)


def _assigns_result(block):
    return any(compare(statement, 'result = __a') for statement in block.node.body)


def _names(block):
    names = set()
    _traverse(block, {'Name': lambda path: names.add(path.node.value)})
    return names
