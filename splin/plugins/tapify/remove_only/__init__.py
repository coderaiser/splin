from splin.types import isName

TEMPLATES = ('__a.only(__b)', '__a.only(__b, __c)')


def report():
    return "Remove 'test.only'"


def replace():
    return {
        '__a.only(__b)': '__a(__b)',
        '__a.only(__b, __c)': '__a(__b, __c)',
    }


def match():
    return dict.fromkeys(TEMPLATES, _is_test)


def _is_test(variables, _path):
    target = variables['__a']
    return isName(target) and target.value.startswith('test')
