def is_top_level(path):
    return path.parent is not None and path.parent.parent is None


def to_function(name, is_value):
    template = f'{name} = __a'

    def report():
        return f"'{name}' should be a function"

    def check(variables, path):
        return is_top_level(path) and is_value(variables['__a'])

    def match():
        return {template: check}

    def replace():
        return {template: f'def {name}():\n    return __a'}

    return report, match, replace
