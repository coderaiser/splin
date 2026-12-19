from splin.operator import declare

DECLARATIONS = {
    'test': 'from tapify import test',
    'stub': 'from tapify import stub',
}

_rule = declare(DECLARATIONS)

report = _rule.report
traverse = _rule.traverse
fix = _rule.fix
