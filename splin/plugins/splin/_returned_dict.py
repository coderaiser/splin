from splin.operator import get_template_values
from splin.types import is_dict


def returned_dict(statement, name):
    function = get_template_values(statement, f'def {name}():\n    __body')
    if function is None:
        return None
    last = len(function['__body']) - 1
    returned = get_template_values(function['__body'][last], 'return __a')
    if returned is None or not is_dict(returned['__a']):
        return None
    return last, returned['__a']
