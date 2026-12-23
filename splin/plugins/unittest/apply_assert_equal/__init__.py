from splin import template
from splin.operator import createTypeChecker

NAMES = {
    'assertEquals': 'assertEqual',
    'assertNotEquals': 'assertNotEqual',
    'assertRegexpMatches': 'assertRegex',
    'assert_': 'assertTrue',
}


def report(path):
    old = path.node.attr.value
    return f"Use '{NAMES[old]}()' instead of '{old}()'"


def include():
    return ['Attribute']


def fix(path):
    path.node.attr = template(NAMES[path.node.attr.value])


filter = createTypeChecker(
    [
        ('-: node.value.value', '!=', 'self'),
        ('+: node.attr.value ->', NAMES.__contains__),
    ]
)
