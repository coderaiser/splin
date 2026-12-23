def one():
    f = open('a')
    f.read()
    f.close(); x = 1


def two():
    f = open('a')
    f.read()
    f.flush()
