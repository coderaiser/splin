from splin.operator import get_property
from splin.plugins._library import keyword_arg, qualified


def report():
    return "Use 'capture_output=True' for both pipes"


def include():
    return ['Call']


def filter(path):
    if qualified(path, path.node.func) != 'subprocess.run':
        return False
    args = path.node.args
    return all(_is_pipe(path, get_property(args, name)) for name in ('stdout', 'stderr'))


def fix(path):
    args = path.node.args
    out, err = (get_property(args, name) for name in ('stdout', 'stderr'))
    new = keyword_arg('capture_output=True', comma=out.comma)
    kept = [new if arg == out else arg for arg in args if arg != err]
    kept[-1].comma = args[-1].comma
    path.node.args = kept


def _is_pipe(path, arg):
    return bool(arg) and qualified(path, arg.value) == 'subprocess.PIPE'
