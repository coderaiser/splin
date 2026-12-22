try:
    a()
except KeyError:
    raise ValueError('x')

try:
    a()
except (KeyError, IndexError) as e:
    if b:
        raise ValueError('y')
