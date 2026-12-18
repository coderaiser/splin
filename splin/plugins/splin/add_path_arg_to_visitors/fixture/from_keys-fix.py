def traverse():
    return dict.fromkeys(TYPES, lambda path: path.remove())
