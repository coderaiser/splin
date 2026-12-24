import re

from splin.plugins.regexp._pattern import pattern_of, set_pattern

ESCAPE = re.compile(r'(?<!\\)((?:\\\\)*)\\([:,;!@%=<>/])')


def report():
    return 'Remove a useless escape from a regular expression'


def include():
    return ['Call']


def filter(path):
    text = pattern_of(path)
    return text is not None and bool(ESCAPE.search(text))


def fix(path):
    set_pattern(path, ESCAPE.sub(r'\1\2', pattern_of(path)))
