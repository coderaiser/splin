from splin import template
from splin.operator import get_property
from splin.plugins._library import keyword_of, uses

UPDATE = '__a.update_repo_visibility(__args)'


def report():
    return "Use 'update_repo_settings()' instead of 'update_repo_visibility()'"


def match():
    return {
        UPDATE: lambda _variables, path: (
            _is_supported(path.node.args) and uses(path, 'huggingface_hub')
        )
    }


def replace():
    return {UPDATE: transform}


def _is_supported(args):
    positional = [arg for arg in args if not keyword_of(arg)]
    return len(positional) <= 1 and bool(get_property(args, 'private'))


def transform(_variables, path):
    path.node.func.attr = template('update_repo_settings')
