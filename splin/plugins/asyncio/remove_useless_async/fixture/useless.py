async def _one():
    return 1


async def _unused():
    pass


async def main():
    x = await _one()
    await x
