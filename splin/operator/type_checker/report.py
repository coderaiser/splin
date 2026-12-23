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
    return f'{path}:{int(line) + index + 1}'


def _show(rule):
    if callable(rule):
        return rule.__name__
    if isinstance(rule, (list, tuple)):
        return f'({", ".join(_show(part) for part in rule)})'
    return repr(rule)
