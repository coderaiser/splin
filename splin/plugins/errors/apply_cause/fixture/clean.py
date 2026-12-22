try:
    a()
except KeyError:
    raise
except IndexError:
    raise ValueError
except TypeError as e:
    raise ValueError('x') from None
except OSError:

    def f():
        raise ValueError('x')

except:
    raise ValueError('x')


def g(error):
    try:
        a()
    except KeyError:
        raise ValueError(error)


raise ValueError('x')
