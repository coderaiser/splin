__all__ = ["merge"]


def _call_all(functions):
    def visit(path):
        for function in functions:
            function(path)

    return visit


def merge(visitor_maps):
    grouped = {}
    for visitors in visitor_maps:
        for name, function in visitors.items():
            grouped.setdefault(name, []).append(function)
    return {name: _call_all(functions) for name, functions in grouped.items()}
