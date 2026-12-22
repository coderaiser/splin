from splin.operator import remove
from splin.plugins._library import CALL, keyword_of, qualified


def report():
    return 'Remove removed download arguments'


DOWNLOADS = ('huggingface_hub.hf_hub_download', 'huggingface_hub.snapshot_download')
USELESS = ('local_dir_use_symlinks', 'resume_download')


def match():
    return {
        CALL: lambda variables, path: (
            any(map(_is_useless, path.node.args)) and qualified(path, variables['__a']) in DOWNLOADS
        )
    }


def replace():
    return {CALL: transform}


def _is_useless(arg):
    return keyword_of(arg) in USELESS


def transform(_variables, path):
    for index, arg in enumerate(path.node.args):
        if _is_useless(arg):
            remove(path.get(f'args.{index}'))
