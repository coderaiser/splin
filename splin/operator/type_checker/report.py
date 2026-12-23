import ast
from pathlib import Path

__all__ = ['report']


def report(coverage):
    lines = []
    for location, (covered, rules) in coverage.items():
        for index, rule in enumerate(rules):
            if index not in covered:
                lines += [f'🧨 Uncovered Checkers found at index: {index + 1}', _show(rule)]
                lines.append(f'at {_line_of(location, index)}\n')
    if lines:
        return 1, '\n'.join(lines)
    return 0, '# 🌴 Checkers Covered'


def _line_of(location, index):
    path, _, line = location.rpartition(':')
    rules = _rules_at(Path(path), int(line))
    found = rules[index].lineno if index < len(rules) else line
    return f'{path}:{found}'


def _rules_at(path, line):
    if not path.is_file():
        return []
    for node in ast.walk(ast.parse(path.read_bytes())):
        if isinstance(node, ast.Call) and node.lineno == line and node.args:
            return getattr(node.args[0], 'elts', [])
    return []


def _show(rule):
    if callable(rule):
        return rule.__name__
    if isinstance(rule, (list, tuple)):
        return f'({", ".join(_show(part) for part in rule)})'
    return repr(rule)
