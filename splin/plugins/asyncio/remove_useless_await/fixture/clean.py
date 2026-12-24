async def f(x):
    await x
    await g()
    await x.y
