from splin import template
from splin.operator import createTypeChecker, extract, is_type_exists, replace_with
from splin.plugins.type_checker._dsl import checker_rules, text_of, traverse_checkers
from splin.types import isTuple, type_of


def report(path):
    name = extract(path.node) if isNamed(path) else type_of(path.node)
    return f"Add missing tuple around: '{name}'"


def fix(path):
    replace_with(path, _wrapped(path))


def traverse(*, push):
    def visit(_path, array):
        rules = checker_rules(array)
        if _is_consistent(rules):
            return
        for rule in rules:
            if not isTuple(rule):
                push(rule)

    return traverse_checkers(visit)


def _is_consistent(rules):
    return any(all(map(check, rules)) for check in (isTuple, _is_simple, _is_dsl))


def _is_dsl(rule):
    return (text_of(rule) or '').startswith(('+', '-'))


_is_simple = createTypeChecker(
    [
        ('-: -> Tuple',),
        ('+: -> !', _is_dsl),
    ]
)


isNamed = createTypeChecker(
    [
        '+: -> SimpleString',
        '+: -> Name',
        '+: -> Attribute',
    ]
)


def _wrapped(rule):
    text = text_of(rule)
    if text is None:
        return template("('+', __a)", {'__a': rule.node})
    if not _is_dsl(rule) and is_type_exists(text):
        return template(f"('+: -> {text}',)")
    return template('(__a,)', {'__a': rule.node})
