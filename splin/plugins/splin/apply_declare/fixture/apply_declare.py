from splin.operator import declare

DECLARATIONS = {'compare': 'from splin.operator import compare'}

_rule = declare(DECLARATIONS)

report = _rule.report
traverse = _rule.traverse
fix = _rule.fix
