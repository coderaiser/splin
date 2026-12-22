from splin.plugins._library import mover

include, filter, fix = mover(
    {
        ('django.db.transaction', 'savepoint'): ('django.db.transaction', 'savepoint_create'),
    }
)


def report():
    return "Use 'savepoint_create()' instead of 'savepoint()'"
