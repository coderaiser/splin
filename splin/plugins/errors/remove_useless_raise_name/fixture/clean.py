try:
    a()
except E as error:
    raise other
except E as error:
    raise error from None
except E:
    raise error
except E as error:

    def f():
        raise error

raise error
