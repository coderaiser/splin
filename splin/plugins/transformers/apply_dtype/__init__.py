from splin.plugins._library import CALL, can_rename, qualified, rename_keywords

NAMES = {'torch_dtype': 'dtype'}


def report():
    return "Use 'dtype' instead of 'torch_dtype'"


def match():
    return {
        CALL: lambda variables, path: (
            can_rename(path.node.args, NAMES) and _is_loader(qualified(path, variables['__a']))
        )
    }


def replace():
    return {CALL: lambda _variables, path: rename_keywords(path.node.args, NAMES)}


def _is_loader(name):
    return name.startswith('transformers.') and (
        name.endswith('.from_pretrained') or name == 'transformers.pipeline'
    )
