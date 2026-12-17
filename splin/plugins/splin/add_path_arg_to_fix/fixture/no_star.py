def fix(*args, **kwargs):
    path.remove()


async def fix(*args):
    path.remove()


async def fix(**kwargs):
    path.remove()


fix = lambda *args, **kwargs: path.remove()
