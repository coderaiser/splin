from splin import template
from splin.operator import createTypeChecker, get_template_values
from splin.operator import traverse as _traverse
from splin.plugins.tapify._guards import is_collection, is_not_ok_sentinel
from splin.plugins.tapify._statements import expression_of
from splin.types import isSimpleString

OPERATORS = ('equal', 'deep_equal')


def report():
    return 'Extract result from assertion'


def traverse(*, push):
    def visit(block):
        names = _names(block)
        for index, statement in enumerate(block.node.body):
            if _plan(statement, names):
                push(block.get(f'body.{index}'))

    return {'IndentedBlock': visit}


def fix(path):
    block = path.parent
    variable, argument = _plan(path.node, _names(block))
    assignment = template(f'{variable} = __a', {'__a': argument}, statement=True)
    argument.value = template(variable)
    body = block.node.body
    index = body.index(path.node)
    block.node.body = [*body[:index], assignment, *body[index:]]


_is_result = createTypeChecker(
    [
        '+: -> Call',
        '+: -> Attribute',
        '+: -> Subscript',
    ]
)


def _is_expected(argument):
    return is_collection(argument) or isSimpleString(argument.value)


def _plan(statement, names):
    expression = expression_of(statement)
    if expression is None:
        return None
    for name in OPERATORS:
        found = get_template_values(expression, f't.{name}(__a, __b)')
        if found and is_not_ok_sentinel(found['__b']):
            continue
        if found and _is_result(found['__a'].value) and 'result' not in names:
            return 'result', found['__a']
        if found and _is_expected(found['__b']) and 'expected' not in names:
            return 'expected', found['__b']
    return None


def _names(block):
    names = set()
    _traverse(block, {'Name': lambda path: names.add(path.node.value)})
    return names
