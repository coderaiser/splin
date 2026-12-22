from django.core import mail
from django.core.mail import EmailMessage, send_mail

send_mail('s', 'm', 'a@b.c', to, fail_silently=True)
mail.mail_admins('s', 'm', fail_silently=True, connection=connection)
EmailMessage('s', 'b', 'a@b.c', to, bcc=hidden)
