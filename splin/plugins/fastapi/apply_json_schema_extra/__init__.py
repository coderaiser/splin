from splin.plugins._library import CALL, find_keyword, keyword_of, qualified, replace_args
from splin.plugins.fastapi._params import is_param

KNOWN = [
    'alias',
    'alias_priority',
    'allow_inf_nan',
    'convert_underscores',
    'decimal_places',
    'default',
    'default_factory',
    'deprecated',
    'description',
    'discriminator',
    'embed',
    'example',
    'examples',
    'fail_fast',
    'ge',
    'gt',
    'include_in_schema',
    'json_schema_extra',
    'le',
    'lt',
    'max_digits',
    'max_length',
    'media_type',
    'min_length',
    'multiple_of',
    'openapi_examples',
    'pattern',
    'regex',
    'serialization_alias',
    'strict',
    'title',
    'union_mode',
    'validate_default',
    'validation_alias',
]


def report():
    return "Use 'json_schema_extra' instead of unknown arguments"


def _unknown(args):
    return [arg for arg in args if keyword_of(arg) and keyword_of(arg) not in KNOWN]


def match():
    return {
        CALL: lambda variables, path: (
            _unknown(path.node.args)
            and not find_keyword(path.node.args, 'json_schema_extra')
            and is_param(qualified(path, variables['__a']))
        )
    }


def transform(_variables, path):
    args = list(path.node.args)
    moved = _unknown(args)
    values = {f'__v{index}': arg.value for index, arg in enumerate(moved)}
    items = ', '.join(f"'{keyword_of(arg)}': __v{index}" for index, arg in enumerate(moved))
    text = 'json_schema_extra={' + items + '}'
    path.node.args = replace_args(args, moved, text, values)


def replace():
    return {CALL: transform}
