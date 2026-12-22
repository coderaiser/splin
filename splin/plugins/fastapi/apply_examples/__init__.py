from splin import template
from splin.plugins._library import CALL, find_keyword, qualified
from splin.plugins.fastapi._params import is_param


def report():
    return "Use 'examples' instead of 'example'"


def match():
    return {
        CALL: lambda variables, path: (
            find_keyword(path.node.args, 'example')
            and not find_keyword(path.node.args, 'examples')
            and is_param(qualified(path, variables['__a']))
        )
    }


def transform(_variables, path):
    arg = find_keyword(path.node.args, 'example')
    arg.keyword = template('examples')
    arg.value = template('[__a]', {'__a': arg.value})


def replace():
    return {CALL: transform}
