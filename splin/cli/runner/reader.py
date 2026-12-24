from splin.runner import Place, Position


def read(path):
    try:
        return path.read_text(), []
    except (OSError, ValueError) as error:
        return None, [Place('system', str(error), Position(1, 1))]
