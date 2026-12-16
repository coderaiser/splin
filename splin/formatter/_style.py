import sys

CODES = {
    "bold": "1",
    "underline": "4",
    "red": "31",
    "gray": "90",
    "redBright": "91",
}


def paint(text, *codes, enabled):
    if not enabled:
        return text
    return f"\x1b[{';'.join(codes)}m{text}\x1b[0m"


def style(text, *names, enabled=None):
    if enabled is None:
        enabled = sys.stdout.isatty()
    return paint(text, *(CODES[name] for name in names), enabled=enabled)
