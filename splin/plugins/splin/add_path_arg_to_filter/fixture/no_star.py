def filter(*args, **kwargs):
    return True


async def filter(*args):
    return True


async def filter(**kwargs):
    return True


filter = lambda *args, **kwargs: True
