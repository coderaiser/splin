from splin.operator import createTypeChecker, extract, is_simple
from splin.plugins._library import uses

ENCODE = '__a.encode_plus(__args)'


def report():
    return "Call the tokenizer instead of 'encode_plus()'"


def match():
    return {
        ENCODE: lambda variables, path: (
            _is_tokenizer(variables['__a']) and uses(path, 'transformers')
        )
    }


def replace():
    return {ENCODE: transform}


def _names_tokenizer(node):
    return 'tokenizer' in str(extract(node)).lower()


_is_tokenizer = createTypeChecker(
    [
        ('-: -> !', is_simple),
        ('+', _names_tokenizer),
    ]
)


def transform(variables, path):
    path.node.func = variables['__a']
