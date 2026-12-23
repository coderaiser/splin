from splin.plugins._library import mover

TABLE = {
    ('numpy', 'row_stack'): ('numpy', 'vstack'),
}


def report():
    return "Use 'vstack()' instead of 'row_stack()'"


include, filter, fix = mover(TABLE)
