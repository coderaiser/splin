from splin.plugins._library import CALL, can_rename, qualified, rename_keywords

NAMES = {'check': 'condition'}


def report():
    return "Use 'condition' instead of 'check'"


def match():
    return {
        CALL: lambda variables, path: (
            can_rename(path.node.args, NAMES)
            and qualified(path, variables['__a']) == 'django.db.models.CheckConstraint'
        )
    }


def replace():
    return {CALL: lambda _variables, path: rename_keywords(path.node.args, NAMES)}
