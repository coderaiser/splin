# top


@decorator  # a
# b
@other
def f(
    a,  # one
    # two
    b,
):  # head
    # only comment before body
    x = [  # open
        1,  # one
        # between
        2,
    ]
    if a:  # if
        pass
    # before elif
    elif b:
        pass
    # before else
    else:  # else
        pass
    try:  # try
        pass
    # before except
    except Exception:  # exc
        pass
    finally:  # fin
        pass
    y = 1 + \
        2  # cont
    z = {  # d
        'a': 1,  # a
    }
    return foo(  # call
        x,
        # arg
    )


class A:  # cls
    # doc
    x = 1
    # trailing in class


lam = lambda: 1  # lam
with open('f') as fh:  # w
    pass
for i in range(1):  # loop
    # body
    continue
async def g():  # ag
    await h()  # aw
if True:
    pass
    # end of block
# last
