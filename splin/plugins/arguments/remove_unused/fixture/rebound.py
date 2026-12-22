def a(selection):
    if selection:
        get = selection.get
    else:

        def get(y):
            return None

    return get(1)
