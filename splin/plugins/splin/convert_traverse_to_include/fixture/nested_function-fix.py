import os


def include():
    return ['Name']


def filter(path):
    def check():
        return True

    if not check():
        return False
    return True
