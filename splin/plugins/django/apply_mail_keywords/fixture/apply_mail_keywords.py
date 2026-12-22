from django.core import mail
from django.core.mail import EmailMessage, send_mail

send_mail('s', 'm', 'a@b.c', to, True)
mail.mail_admins('s', 'm', True, connection)
EmailMessage('s', 'b', 'a@b.c', to, hidden)
