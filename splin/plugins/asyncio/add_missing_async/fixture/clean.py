async def f():
    await g()
def h():
    async def i():
        await g()
    return i
def j():
    g()
