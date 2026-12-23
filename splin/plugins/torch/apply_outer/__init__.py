from splin.plugins._library import mover

TABLE = {
    ('torch', 'ger'): ('torch', 'outer'),
}


def report():
    return "Use 'outer()' instead of 'ger()'"


include, filter, fix = mover(TABLE)
