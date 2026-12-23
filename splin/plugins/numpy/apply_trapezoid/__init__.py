from splin.plugins._library import mover

TABLE = {
    ('numpy', 'trapz'): ('numpy', 'trapezoid'),
}


def report():
    return "Use 'trapezoid()' instead of 'trapz()'"


include, filter, fix = mover(TABLE)
