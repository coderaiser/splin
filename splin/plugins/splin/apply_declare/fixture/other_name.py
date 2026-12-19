from splin.operator import declare

DECLARATIONS = {'compare': 'from splin.operator import compare'}

rule = declare(DECLARATIONS)

report = rule.report
traverse = rule.traverse
fix = rule.fix
