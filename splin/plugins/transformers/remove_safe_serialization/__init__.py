from splin.operator import compare, extract, is_simple, remove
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


def _is_useless(arg):
    return keyword_of(arg) == 'safe_serialization' and compare(arg.value, 'True')


def _is_saver(node):
    return is_simple(node) and str(extract(node)).endswith(('.save_pretrained', '.push_to_hub'))


def transform(_variables, path):
    for index, arg in enumerate(path.node.args):
        if _is_useless(arg):
            remove(path.get(f'args.{index}'))
