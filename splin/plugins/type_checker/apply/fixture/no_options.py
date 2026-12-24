def is_attribute(path):
    return isAttribute(path, value='a')


def is_other_field(path):
    return isName(path, lpar='a')


def is_two_fields(path):
    return isName(path, value='a', lpar='b')


def is_variable(path):
    return isName(path, value=name)


def is_number(path):
    return isName(path, value=1)


def is_positional(path):
    return isName(path, 'a')


def is_reference(path):
    return is_ready(path, value='a')


def is_unknown(path):
    return isName(other, value='a')


def is_first_of_chain(path):
    if isName(path, value='a'):
        return True

    return False


def is_star(path):
    return isName(path, **options)
