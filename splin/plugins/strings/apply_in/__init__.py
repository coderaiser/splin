from splin.plugins.strings._string import is_string
from splin.types import isName, isSimpleString

TEMPLATES = {
    '__a.find(__b) != -1': '__b in __a',
    '__a.find(__b) >= 0': '__b in __a',
    '__a.find(__b) == -1': '__b not in __a',
}


def report():
    return "Use 'in' instead of 'find()'"


def match():
    return dict.fromkeys(TEMPLATES, _is_text)


def replace():
    return TEMPLATES


def _is_text(variables, path):
    text, part = variables['__a'], variables['__b'].value
    if not isName(text):
        return False
    is_part = isSimpleString(part) or (isName(part) and is_string(path, part.value))
    return is_part and is_string(path, text.value)
