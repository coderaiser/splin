from splin.formatters.codeframe import create_formatter as create_codeframe
from splin.formatters.progress import ProgressFormatter


def create_formatter(colors=False, **_):
    return ProgressFormatter(create_codeframe(colors))
