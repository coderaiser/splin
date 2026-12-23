from splin import template
from splin.operator import get_property
from splin.plugins._library import CALL, qualified
from splin.plugins.fastapi._params import is_param


def report():
    return "Use 'examples' instead of 'example'"


def match():
    return {
        CALL: lambda variables, path: (
            get_property(path.node.args, 'example')
            and not get_property(path.node.args, 'examples')
            and is_param(qualified(path, variables['__a']))
        )
    }


def replace():
    return {CALL: transform}


def transform(_variables, path):
    arg = get_property(path.node.args, 'example')
    arg.keyword = template('examples')
    arg.value = template('[__a]', {'__a': arg.value})
