from splin import template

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


def filter(path):
    node = path.node
    return node.attr.value in NAMES and getattr(node.value, 'value', None) == 'self'


def fix(path):
    path.node.attr = template(NAMES[path.node.attr.value])
