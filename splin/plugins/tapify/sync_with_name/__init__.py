def report():
    return "'stub().with_name()' should be synced with the variable name"


def match():
    return {'__a = stub().with_name(__b)': _is_other}


def replace():
    return {'__a = stub().with_name(__b)': _sync}


def _is_other(variables, _path):
    name = variables['__a']
    text = variables['__b'].value
    return getattr(text, 'evaluated_value', name.value) != name.value


def _sync(variables, _path):
    return f"{variables['__a'].value} = stub().with_name('{variables['__a'].value}')"
