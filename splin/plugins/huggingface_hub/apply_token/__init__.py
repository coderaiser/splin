from splin.plugins._library import CALL, can_rename, qualified, rename_keywords

NAMES = {'use_auth_token': 'token'}


def report():
    return "Use 'token' instead of 'use_auth_token'"


def match():
    return {
        CALL: lambda variables, path: (
            can_rename(path.node.args, NAMES)
            and qualified(path, variables['__a']).startswith('huggingface_hub.')
        )
    }


def replace():
    return {CALL: lambda _variables, path: rename_keywords(path.node.args, NAMES)}
