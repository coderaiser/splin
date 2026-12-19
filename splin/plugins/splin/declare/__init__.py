from splin.operator import declare

DECLARATIONS = {
    'babel': 'from splin import babel',
    'operator': 'from splin import operator',
    'template': 'from splin import template',
    'compare': 'from splin.operator import compare',
    'get_template_values': 'from splin.operator import get_template_values',
    'remove': 'from splin.operator import remove',
    'replace_with': 'from splin.operator import replace_with',
    'add_args': 'from splin.operator import add_args',
    'uses_unbound': 'from splin.operator import uses_unbound',
    'bind': 'from splin.operator import bind',
}

_rule = declare(DECLARATIONS)

report = _rule.report
traverse = _rule.traverse
fix = _rule.fix
