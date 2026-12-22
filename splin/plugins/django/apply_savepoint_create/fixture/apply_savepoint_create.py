from django.db import transaction
from django.db.transaction import savepoint

a = transaction.savepoint()
b = savepoint()
