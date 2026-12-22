try:
    a()
except E:
    raise


def f():
    # why
    try:
        b()
        c()
    except (A, B):
        raise
    except:
        raise
