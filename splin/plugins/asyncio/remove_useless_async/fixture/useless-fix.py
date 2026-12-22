def _one():
    return 1


def _unused():
    pass


async def main():
    x = _one()
    await x
