def is_top_level(path):
    return path.parent is not None and path.parent.parent is None


def conversion(name, is_value, returns='__a'):
    template = f'{name} = __a'

    def check(variables, path):
        return is_top_level(path) and is_value(variables['__a'])

    return template, check, f'def {name}():\n    return {returns}'


def to_function(name, is_value):
    template, check, replacement = conversion(name, is_value)

    def report():
        return f"'{name}' should be a function"

    def match():
        return {template: check}

    def replace():
        return {template: replacement}

    return report, match, replace
