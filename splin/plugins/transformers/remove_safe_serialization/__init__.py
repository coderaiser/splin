from splin.operator import compare, createTypeChecker, extract, is_simple, remove
from splin.plugins._library import CALL, keyword_of, uses


def report():
    return "Remove useless 'safe_serialization'"


def match():
    return {
        CALL: lambda variables, path: (
            any(map(_is_useless, path.node.args))
            and _is_saver(variables['__a'])
            and uses(path, 'transformers')
            and not uses(path, 'diffusers')
        )
    }


def replace():
    return {CALL: transform}


def _is_other_keyword(arg):
    return keyword_of(arg) != 'safe_serialization'


def _is_true(value):
    return compare(value, 'True')


def _names_saver(node):
    return str(extract(node)).endswith(('.save_pretrained', '.push_to_hub'))


_is_useless = createTypeChecker(
    [
        ('-', _is_other_keyword),
        ('+: value', _is_true),
    ]
)


_is_saver = createTypeChecker(
    [
        ('-: -> !', is_simple),
        ('+', _names_saver),
    ]
)


def transform(_variables, path):
    for index, arg in enumerate(path.node.args):
        if _is_useless(arg):
            remove(path.get(f'args.{index}'))
