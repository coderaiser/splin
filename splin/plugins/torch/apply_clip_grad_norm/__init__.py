from splin.plugins._library import mover

TABLE = {
    ('torch.nn.utils', 'clip_grad_norm'): ('torch.nn.utils', 'clip_grad_norm_'),
}


def report():
    return "Use 'clip_grad_norm_()' instead of 'clip_grad_norm()'"


include, filter, fix = mover(TABLE)
