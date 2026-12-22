try:
    a()
except KeyError as error:
    raise ValueError('x') from error

try:
    a()
except (KeyError, IndexError) as e:
    if b:
        raise ValueError('y') from e
