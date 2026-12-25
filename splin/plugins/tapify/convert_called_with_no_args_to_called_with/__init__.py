from splin.types import isList

TEMPLATES = (
    't.called_with_no_args(__a, __b)',
    't.called_with_no_args(__a, __b, __c)',
)


def report():
    return "Use 't.called_with()' when arguments are present"


def replace():
    return {
        't.called_with_no_args(__a, __b)': 't.called_with(__a, __b)',
        't.called_with_no_args(__a, __b, __c)': 't.called_with(__a, __b, __c)',
    }


def match():
    return dict.fromkeys(TEMPLATES, _has_args)


def _has_args(variables, _path):
    value = variables['__b'].value
    return isList(value) and bool(value.elements)
