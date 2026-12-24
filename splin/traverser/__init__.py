__all__ = ['merge']


def _call_all(functions):
    def visit(path):
        for function in functions:
            function(path)

    return visit


def _phases(visitor):
    if callable(visitor):
        return {'enter': visitor}
    return visitor


def _join(phases):
    joined = {phase: _call_all(functions) for phase, functions in phases.items()}
    return joined['enter'] if list(joined) == ['enter'] else joined


def merge(visitor_maps):
    grouped = {}
    for visitors in visitor_maps:
        for name, visitor in visitors.items():
            for phase, function in _phases(visitor).items():
                grouped.setdefault(name, {}).setdefault(phase, []).append(function)
    return {name: _join(phases) for name, phases in grouped.items()}
