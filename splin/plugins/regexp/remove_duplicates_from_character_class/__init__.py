import re

from splin.plugins.regexp._pattern import pattern_of, set_pattern

CLASS = re.compile(r'(?<!\\)\[(\^?)([A-Za-z0-9_]+)\]')


def report():
    return 'Remove duplicates from a character class'


def include():
    return ['Call']


def filter(path):
    text = pattern_of(path)
    return text is not None and _simplified(text) != text


def fix(path):
    set_pattern(path, _simplified(pattern_of(path)))


def _simplified(text):
    return CLASS.sub(lambda found: f'[{found[1]}{"".join(dict.fromkeys(found[2]))}]', text)
