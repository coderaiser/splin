import importlib

from splin.formatter._style import paint, style
from splin.formatter.event import FileEvent
from splin.formatter.protocol import Formatter

__all__ = [
    'FileEvent',
    'Formatter',
    'UnknownFormatterError',
    'create_formatter',
    'paint',
    'style',
]


class UnknownFormatterError(Exception):
    pass


def create_formatter(name, **options):
    module_name = f'splin.formatters.{name.replace("-", "_")}'
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as error:
        if error.name != module_name:
            raise
        raise UnknownFormatterError(name) from error
    return module.create_formatter(**options)
