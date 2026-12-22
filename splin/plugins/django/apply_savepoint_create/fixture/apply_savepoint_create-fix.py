from django.db import transaction
from django.db.transaction import savepoint_create

a = transaction.savepoint_create()
b = savepoint_create()
