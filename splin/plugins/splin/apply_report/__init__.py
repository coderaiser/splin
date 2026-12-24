def report():
    return "Remove the message from a 'no report' assertion"


def replace():
    return {
        't.no_report(__a, "__b")': 't.no_report(__a)',
        't.no_report_after_transform(__a, "__b")': 't.no_report_after_transform(__a)',
        't.no_transform(__a, "__b")': 't.no_transform(__a)',
    }
