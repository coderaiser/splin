from splin.operator import compare
from splin.plugins._library import (
    CALL,
    add_import,
    find_keyword,
    imported,
    keyword_of,
    qualified,
    replace_args,
)

LOADS = ('load_in_4bit', 'load_in_8bit')


def report():
    return "Use 'quantization_config' instead of 'load_in_4bit' and 'load_in_8bit'"


def match():
    return {
        CALL: lambda variables, path: (
            _is_quantized(path.node.args)
            and not find_keyword(path.node.args, 'quantization_config')
            and _is_supported(path, variables['__a'])
        )
    }


def replace():
    return {CALL: transform}


def _is_quantized(args):
    found = [find_keyword(args, name) for name in LOADS]
    return any(arg and compare(arg.value, 'True') for arg in found)


def _is_supported(path, func):
    name = qualified(path, func)
    if not name.startswith('transformers.') or not name.endswith('.from_pretrained'):
        return False
    head = name.split('.')[1]
    names = imported(path)
    return 'transformers' in names.values() or f'transformers.{head}' in names.values()


def _config_name(path):
    for local, full in imported(path).items():
        if full == 'transformers.BitsAndBytesConfig':
            return local
    for local, full in imported(path).items():
        if full == 'transformers':
            return f'{local}.BitsAndBytesConfig'
    add_import(path, 'transformers', 'BitsAndBytesConfig')
    return 'BitsAndBytesConfig'


def transform(_variables, path):
    args = list(path.node.args)
    moved = [
        arg for arg in args if keyword_of(arg) in LOADS or keyword_of(arg).startswith('bnb_4bit_')
    ]
    values = {f'__v{index}': arg.value for index, arg in enumerate(moved)}
    inner = ', '.join(f'{keyword_of(arg)}=__v{index}' for index, arg in enumerate(moved))
    text = f'quantization_config={_config_name(path)}({inner})'
    path.node.args = replace_args(args, moved, text, values)
