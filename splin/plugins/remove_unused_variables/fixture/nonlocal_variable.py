def run():
    count = 0

    def inner():
        nonlocal count
        count = 1

    return inner
