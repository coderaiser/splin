from splin.plugins._library import CALL, keyword_arg, keyword_of, qualified

MESSAGE = ['bcc', 'connection', 'attachments', 'headers']
SIGNATURES = {
    'send_mail': (4, ['fail_silently', 'auth_user', 'auth_password', 'connection', 'html_message']),
    'send_mass_mail': (1, ['fail_silently', 'auth_user', 'auth_password', 'connection']),
    'mail_admins': (2, ['fail_silently', 'connection', 'html_message']),
    'mail_managers': (2, ['fail_silently', 'connection', 'html_message']),
    'get_connection': (1, ['fail_silently']),
    'EmailMessage': (4, [*MESSAGE, 'cc', 'reply_to']),
    'EmailMultiAlternatives': (4, [*MESSAGE, 'alternatives', 'cc', 'reply_to']),
}


def report():
    return 'Pass the optional mail arguments by keyword'


def _signature(name):
    head, _, last = name.rpartition('.')
    return SIGNATURES.get(last) if head == 'django.core.mail' else None


def _is_positional(args, signature):
    if not signature:
        return False
    count, names = signature
    positional = [arg for arg in args if not keyword_of(arg)]
    return count < len(positional) <= count + len(names) and not any(arg.star for arg in positional)


def match():
    return {
        CALL: lambda variables, path: _is_positional(
            path.node.args, _signature(qualified(path, variables['__a']))
        )
    }


def transform(variables, path):
    count, names = _signature(qualified(path, variables['__a']))
    args = list(path.node.args)
    for index, name in enumerate(names, count):
        if index < len(args) and not keyword_of(args[index]):
            old = args[index]
            args[index] = keyword_arg(f'{name}=__v', {'__v': old.value}, old.comma)
    path.node.args = args


def replace():
    return {CALL: transform}
