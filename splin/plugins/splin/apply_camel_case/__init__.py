import re

from splin import types
from splin.plugins._library import mover

IS_UPPERCASE_PATTERN = re.compile('is[A-Z]')

CHECKERS = {
    re.sub('(?=[A-Z])', '_', name).lower(): name
    for name in types.__all__
    if IS_UPPERCASE_PATTERN.match(name)
}

include, filter, fix = mover(
    {('splin.types', old): ('splin.types', new) for old, new in CHECKERS.items()}
)


def report():
    return 'Use camelCase checkers of splin.types'
