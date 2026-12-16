def report():
    return "Do not pass a default message to an operator"


MESSAGES = {
    "ok": ("should be truthy", 1),
    "not_ok": ("should be falsy", 1),
    "match": ("should match", 2),
    "not_match": ("should not match", 2),
    "equal": ("should equal", 2),
    "not_equal": ("should not equal", 2),
    "deep_equal": ("should deep equal", 2),
    "not_deep_equal": ("should not deep equal", 2),
}
VARIABLES = ["__a", "__b"]


def replace():
    templates = {}
    for operator, (message, count) in MESSAGES.items():
        arguments = ", ".join(VARIABLES[:count])
        for quote in ('"', "'"):
            templates[f"t.{operator}({arguments}, {quote}{message}{quote})"] = (
                f"t.{operator}({arguments})"
            )
    return templates
