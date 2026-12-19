import dataclasses

from splin import operator
from splin.runner._traverser import traverser_visitors


def declarator_visitors(rule, places, fixers, fix):
    declared = operator.declare(rule.declare())
    rule = dataclasses.replace(
        rule, report=declared.report, traverse=declared.traverse, fix=declared.fix
    )
    return traverser_visitors(rule, places, fixers, fix)
