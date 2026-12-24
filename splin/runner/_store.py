from splin import babel


def _create(get, add):
    data = {}

    def store(*args):
        if not args:
            return get(data)
        if add is not _add_item and len(args) == 1:
            return data.get(args[0])
        add(data, *args)
        return None

    store.entries = lambda: list(data.items())
    store.clear = data.clear
    return store


def _add_item(data, item):
    data.setdefault(item, item)


def _set(data, name, value):
    data[name] = value


def _merge(data, name, value):
    data[name] = {**data.get(name, {}), **value}


def _append(data, name, value):
    data.setdefault(name, {}).setdefault(value, value)


def _values(data):
    return list(data.values())


def create_stores():
    return {
        'store': _create(_values, _set),
        'list_store': _create(list, _add_item),
        'path_store': _create(
            lambda data: [path for path in data if not babel.is_removed(path.node)], _add_item
        ),
        'upstore': _create(_values, _merge),
        'uplist': _create(lambda data: [list(items) for items in data.values()], _append),
    }
