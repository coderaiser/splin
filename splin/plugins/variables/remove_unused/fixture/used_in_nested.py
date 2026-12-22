def run():
    count = 1

    def inner():
        return count

    return inner
