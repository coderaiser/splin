import dataclasses

from splin import babel, operator
from splin.runner._traverser import traverser_visitors


def _is_excluded(path, exclude):
    return any(
        babel.type_of(path.node) == key if key.isidentifier() else operator.compare(path.node, key)
        for key in exclude
    )


def includer_visitors(rule, places, fixers, fix):
    exclude = rule.exclude() if rule.exclude else []

    def traverse(*, push):
        def visit(path):
            if _is_excluded(path, exclude):
                return
            if rule.filter is None or rule.filter(path):
                push(path)

        return dict.fromkeys(rule.include(), visit)

    return traverser_visitors(dataclasses.replace(rule, traverse=traverse), places, fixers, fix)
