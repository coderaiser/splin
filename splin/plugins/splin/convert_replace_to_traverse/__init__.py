from splin.plugins.splin._has_fix import has_fix


def report():
    return "Use 'traverse' instead of 'replace' when using 'fix'"


def _has_fix(_variables, path):
    return has_fix(path)


def match():
    return {
        'def replace():\n    __body': _has_fix,
        'replace = __a': _has_fix,
    }


def replace():
    return {
        'def replace():\n    __body': 'def traverse():\n    __body',
        'replace = __a': 'traverse = __a',
    }
