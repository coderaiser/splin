from splin.operator import createTypeChecker
from splin.plugins._library import call_mover

TABLE = {
    'torch.cholesky': 'torch.linalg.cholesky',
}


def report():
    return "Use 'torch.linalg.cholesky()' instead of 'torch.cholesky()'"


accept = createTypeChecker(
    [
        ('-: length', '!=', 1),
        ('-: 0.keyword -> +',),
        ('+: 0.star -> -',),
    ]
)


def rewrite(_path, _old):
    pass


include, filter, fix = call_mover(TABLE, accept=accept, rewrite=rewrite)
