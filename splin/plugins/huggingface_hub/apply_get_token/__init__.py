from splin import template
from splin.operator import get_binding
from splin.plugins._library import add_import, imported, qualified
from splin.types import is_attribute

GET = '__a.get_token()'


def report():
    return "Use 'get_token()' instead of 'HfFolder.get_token()'"


def _is_free(path):
    full = imported(path).get('get_token')
    return full == 'huggingface_hub.get_token' or not (full or get_binding(path, 'get_token'))


def match():
    return {
        GET: lambda variables, path: (
            qualified(path, variables['__a']) == 'huggingface_hub.HfFolder' and _is_free(path)
        )
    }


def transform(variables, path):
    holder = variables['__a']
    if is_attribute(holder):
        path.node.func.value = holder.value
        return
    add_import(path, 'huggingface_hub', 'get_token')
    path.node.func = template('get_token')


def replace():
    return {GET: transform}
