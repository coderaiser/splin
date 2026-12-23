from splin.plugins._library import mover

TABLE = {
    ('numpy', 'product'): ('numpy', 'prod'),
    ('numpy', 'cumproduct'): ('numpy', 'cumprod'),
    ('numpy', 'alltrue'): ('numpy', 'all'),
    ('numpy', 'sometrue'): ('numpy', 'any'),
}


def report():
    return "Use 'prod()', 'cumprod()', 'all()' and 'any()'"


include, filter, fix = mover(TABLE)
