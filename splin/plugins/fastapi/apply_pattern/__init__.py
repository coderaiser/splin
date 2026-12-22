from splin.plugins._library import CALL, can_rename, qualified, rename_keywords
from splin.plugins.fastapi._params import is_param

NAMES = {'regex': 'pattern'}


def report():
    return "Use 'pattern' instead of 'regex'"


def match():
    return {
        CALL: lambda variables, path: (
            can_rename(path.node.args, NAMES) and is_param(qualified(path, variables['__a']))
        )
    }


def replace():
    return {CALL: lambda _variables, path: rename_keywords(path.node.args, NAMES)}
