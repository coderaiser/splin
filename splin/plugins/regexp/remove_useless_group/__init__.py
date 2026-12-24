import re

from splin.plugins.regexp._pattern import pattern_of, set_pattern

GROUP = re.compile(r'(?<!\\)\(\?:([A-Za-z])\)')


def report():
    return 'Remove a useless group'


def include():
    return ['Call']


def filter(path):
    text = pattern_of(path)
    return text is not None and bool(GROUP.search(text))


def fix(path):
    set_pattern(path, GROUP.sub(r'\1', pattern_of(path)))
