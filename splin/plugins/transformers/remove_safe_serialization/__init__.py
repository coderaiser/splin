from splin.operator import compare, createTypeChecker, extract, is_simple, remove
from splin.plugins._library import CALL, keyword_of, uses


def report():
    return "Remove useless 'safe_serialization'"


def match():
    return {
        CALL: lambda variables, path: (
            any(map(isUseless, path.node.args))
            and isSaver(variables['__a'])
            and uses(path, 'transformers')
            and not uses(path, 'diffusers')
        )
    }


def replace():
    return {CALL: transform}


def isOtherKeyword(arg):
    return keyword_of(arg) != 'safe_serialization'


def isTrue(value):
    return compare(value, 'True')


def namesSaver(node):
    return str(extract(node)).endswith(('.save_pretrained', '.push_to_hub'))


isUseless = createTypeChecker(
    [
        ('-', isOtherKeyword),
        ('+: value', isTrue),
    ]
)


isSaver = createTypeChecker(
    [
        ('-: -> !', is_simple),
        ('+', namesSaver),
    ]
)


def transform(_variables, path):
    for index, arg in enumerate(path.node.args):
        if isUseless(arg):
            remove(path.get(f'args.{index}'))
