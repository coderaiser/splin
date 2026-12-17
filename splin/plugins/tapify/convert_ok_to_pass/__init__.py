from splin.types import is_lambda


def report():
    return "Use 't.pass_()' instead of 't.ok()'"


def _is_not_in_lambda(_variables, path):
    parent = path.parent
    while parent is not None:
        if is_lambda(parent.node):
            return False
        parent = parent.parent
    return True


def match():
    return {
        't.ok(True)': _is_not_in_lambda,
    }


def replace():
    return {
        't.ok(True)': 't.pass_()',
    }
