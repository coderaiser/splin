from splin.types import isList


def report():
    return "Remove useless 'not_called' args"


def replace():
    return {
        't.not_called(__a, __b)': 't.not_called(__a)',
    }


def match():
    return {'t.not_called(__a, __b)': lambda variables, _: isList(variables['__b'].value)}
