DECLARATIONS = {
    'babel': 'from splin import babel',
    'operator': 'from splin import operator',
    'template': 'from splin import template',
    'compare': 'from splin.operator import compare',
    'compare_any': 'from splin.operator import compare_any',
    'get_template_values': 'from splin.operator import get_template_values',
    'remove': 'from splin.operator import remove',
    'replace_with': 'from splin.operator import replace_with',
    'insert_after': 'from splin.operator import insert_after',
    'get_binding': 'from splin.operator import get_binding',
    'get_binding_path': 'from splin.operator import get_binding_path',
    'rename': 'from splin.operator import rename',
    'add_args': 'from splin.operator import add_args',
    'uses_unbound': 'from splin.operator import uses_unbound',
    'bind': 'from splin.operator import bind',
}


def declare():
    return DECLARATIONS
