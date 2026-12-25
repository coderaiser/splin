import io
import itertools
import os
import shutil
import time
import unicodedata
from pathlib import Path

from splin.formatter import FileEvent, paint
from splin.formatters.dump import create_formatter as create_dump

OK = '👌'
FRAME_SECONDS = 0.1
BLUE = '#6fbdf1'
BAR_SIZE = 40
MIN_COUNT = 10
MIN_BAR = 10
MIN_NAME = 10
MAX_BMP = 0xFFFF
NAMED = {'red': '31', 'green': '32', 'yellow': '33', 'blue': '34', 'magenta': '35', 'cyan': '36'}


def _is_tty(stream):
    return bool(getattr(stream, 'isatty', lambda: False)())


def _color_codes(color):
    if color.startswith('#'):
        red, green, blue = (int(color[index : index + 2], 16) for index in (1, 3, 5))
        return ('38', '2', str(red), str(green), str(blue))
    return (NAMED.get(color, '39'),)


def _visible_len(text):
    return sum(
        2 if unicodedata.east_asian_width(char) in 'WF' or ord(char) > MAX_BMP else 1
        for char in text
    )


def _truncate(text, limit):
    if limit <= 0:
        return ''
    widths = itertools.accumulate(_visible_len(char) for char in text)
    return text[: sum(1 for width in widths if width <= limit - 1)] + '…'


def render(event, name, color, *, enabled, columns=None):
    width = columns or shutil.get_terminal_size().columns
    errors = paint(str(event.errors_count), '31', enabled=enabled) if event.errors_count else OK
    done = event.index + 1
    prefix = f'{done * 100 // event.count}% | {errors} | {done}/{event.count} | '
    widest = f'100% | {OK} | {event.count}/{event.count} | '
    bar_width = min(BAR_SIZE, max(width - _visible_len(widest) - MIN_NAME - 2, MIN_BAR))
    room = width - bar_width - _visible_len(prefix) - 2
    if _visible_len(name) > room:
        name = _truncate(name, room)
    filled = bar_width * done // event.count
    bar = paint('█' * filled, *_color_codes(color), enabled=enabled) + '░' * (bar_width - filled)
    return f'{bar} {prefix}{name}'


class ProgressBarFormatter:
    def __init__(self, stream, color=BLUE, min_count=0, colors=False, columns=None):
        self.stream = stream
        self.color = color
        self.min_count = min_count
        self.columns = columns
        self.dump = create_dump(colors)
        self.texts = []
        self.is_started = False
        self.pending = None
        self.drawn = float('-inf')

    def tick(self):
        now = time.monotonic()
        if self.pending is None or now - self.drawn < FRAME_SECONDS:
            return
        self.stream.write(self.pending)
        self.stream.flush()
        self.pending = None
        self.drawn = now

    def _draw(self, line):
        if not _is_tty(self.stream):
            self.stream.write(line)
            return
        self.pending = line
        self.tick()

    def _name(self, event):
        prefix = f'{Path.cwd()}{os.sep}'
        return event.name.removeprefix(prefix)

    def _start(self):
        if not self.is_started and _is_tty(self.stream):
            self.stream.write('\x1b[?25l\x1b[?7l')
        self.is_started = True

    def stop(self):
        self.pending = None
        self.drawn = float('-inf')
        if self.is_started and _is_tty(self.stream):
            self.stream.write('\r\x1b[2K\x1b[?7h\x1b[?25h')
        self.is_started = False
        texts, self.texts = self.texts, []
        return '\r' + ''.join(texts) if texts else None

    def report(self, event: FileEvent):
        text = self.dump.report(event)
        if event.count <= self.min_count:
            return text
        if text:
            self.texts.append(text)
        self._start()
        enabled = _is_tty(self.stream)
        erase = '\x1b[K' if enabled else ''
        line = render(event, self._name(event), self.color, enabled=enabled, columns=self.columns)
        self._draw(f'\r{line}{erase}')
        if event.index + 1 < event.count:
            return None
        self.drawn = float('-inf')
        self.tick()
        return self.stop()


def create_formatter(stream, colors=False, **_):
    if os.environ.get('SPLIN_PROGRESS_BAR') == '0' or not _is_tty(stream):
        stream = io.StringIO()
    color = os.environ.get('SPLIN_PROGRESS_BAR_COLOR', BLUE)
    return ProgressBarFormatter(stream, color, MIN_COUNT, colors=colors)
