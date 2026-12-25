def report():
    return "Use 't.equal()' instead of 't.equals()'"


def replace():
    return {
        't.equals(__args)': 't.equal(__args)',
    }
