def read(name):
    # open
    with open(name) as f:
        data = f.read()
        log(data)
    return data
