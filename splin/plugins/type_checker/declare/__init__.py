from splin.operator import declare as declare_names

_RULE = declare_names({'createTypeChecker': 'from splin.operator import createTypeChecker'})


report = _RULE.report
traverse = _RULE.traverse
fix = _RULE.fix
