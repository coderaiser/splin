from splin.plugins._library import mover

TABLE = {
    ('numpy', 'NaN'): ('numpy', 'nan'),
    ('numpy', 'Inf'): ('numpy', 'inf'),
}


def report():
    return "Use 'np.nan' and 'np.inf'"


include, filter, fix = mover(TABLE)
