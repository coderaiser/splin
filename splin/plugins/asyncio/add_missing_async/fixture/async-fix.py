async def f():
    await g()


class A:
    async def m(self):
        x = await g()
