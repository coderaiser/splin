import dataclasses

from splin.runner._traverser import traverser_visitors


def includer_visitors(rule, places, fixers, fix):
    def traverse(*, push):
        def visit(path):
            if rule.filter is None or rule.filter(path):
                push(path)

        return dict.fromkeys(rule.include(), visit)

    return traverser_visitors(dataclasses.replace(rule, traverse=traverse), places, fixers, fix)
