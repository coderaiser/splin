def read(name):
    # open
    f = open(name)
    data = f.read()
    log(data)
    f.close()
    return data
