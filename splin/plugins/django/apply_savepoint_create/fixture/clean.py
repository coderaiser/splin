from django.db import transaction

transaction.savepoint_create()
game.savepoint()
