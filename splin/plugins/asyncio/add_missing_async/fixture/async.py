def f():
    await g()


class A:
    def m(self):
        x = await g()
