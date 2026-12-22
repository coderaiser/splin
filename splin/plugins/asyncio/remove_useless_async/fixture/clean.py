async def public():
    pass


async def _waits():
    await sleep()


async def _loops():
    async for x in y:
        pass


async def _with():
    async with y:
        pass


async def _comp():
    return [x async for x in y]


async def _gen():
    yield 1


@deco
async def _decorated():
    pass


async def _passed():
    pass


run(_passed())


async def _named():
    pass


handler = _named


class A:
    async def _method(self):
        pass
