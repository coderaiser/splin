from django.core.mail import send_mail

send_mail('s', 'm', 'a@b.c', to, fail_silently=True)
send_mail(*args, True, False, None, None, None)
send('s', 'm', 'a@b.c', to, True)
