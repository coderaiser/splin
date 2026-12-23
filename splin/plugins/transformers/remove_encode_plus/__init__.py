from splin.operator import createTypeChecker, extract, is_simple
from splin.plugins._library import uses

ENCODE = '__a.encode_plus(__args)'


def report():
    return "Call the tokenizer instead of 'encode_plus()'"


def match():
    return {
        ENCODE: lambda variables, path: isTokenizer(variables['__a']) and uses(path, 'transformers')
    }


def replace():
    return {ENCODE: transform}


def namesTokenizer(node):
    return 'tokenizer' in str(extract(node)).lower()


isTokenizer = createTypeChecker(
    [
        ('-: -> !', is_simple),
        ('+', namesTokenizer),
    ]
)


def transform(variables, path):
    path.node.func = variables['__a']
