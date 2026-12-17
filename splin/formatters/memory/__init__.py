import ctypes
import importlib
import io
import mmap
import os
import sys
import time
import tracemalloc
from pathlib import Path

from splin.formatter import FileEvent, paint
from splin.formatters.progress_bar import BLUE, ProgressBarFormatter

KILOBYTE = 1024
UNITS = ('b', 'kb', 'mb', 'gb', 'tb')
MINUTE = 60
CARRIAGE_RETURN = '\r'
GREEN, YELLOW, RED, BRIGHT_BLUE = '32', '33', '31', '94'


def format_size(size):
    unit = 0
    value = float(size)
    while value >= KILOBYTE and unit < len(UNITS) - 1:
        value /= KILOBYTE
        unit += 1
    return f'{value:.2f}'.removesuffix('.00') + UNITS[unit]


class ProcessMemory(ctypes.Structure):
    _fields_ = (
        ('cb', ctypes.c_ulong),
        ('page_faults', ctypes.c_ulong),
        ('peak_working_set', ctypes.c_size_t),
        ('working_set', ctypes.c_size_t),
        ('quota_peak_paged_pool', ctypes.c_size_t),
        ('quota_paged_pool', ctypes.c_size_t),
        ('quota_peak_non_paged_pool', ctypes.c_size_t),
        ('quota_non_paged_pool', ctypes.c_size_t),
        ('pagefile', ctypes.c_size_t),
        ('peak_pagefile', ctypes.c_size_t),
    )


def _windows_rss():
    kernel32 = ctypes.WinDLL('kernel32')
    kernel32.GetCurrentProcess.restype = ctypes.c_void_p
    kernel32.K32GetProcessMemoryInfo.argtypes = (
        ctypes.c_void_p,
        ctypes.POINTER(ProcessMemory),
        ctypes.c_ulong,
    )
    memory = ProcessMemory()
    memory.cb = ctypes.sizeof(memory)
    kernel32.K32GetProcessMemoryInfo(kernel32.GetCurrentProcess(), ctypes.byref(memory), memory.cb)
    return memory.working_set


def _unix_rss():
    peak = importlib.import_module('resource').getrusage(0).ru_maxrss
    return peak if sys.platform == 'darwin' else peak * KILOBYTE


def _proc_rss(statm):
    return int(Path(statm).read_text().split()[1]) * mmap.PAGESIZE


def _peak_rss():
    return _windows_rss() if os.name == 'nt' else _unix_rss()


def read_rss(statm='/proc/self/statm'):
    try:
        return _proc_rss(statm)
    except (OSError, ValueError, IndexError):
        return _peak_rss()


def read_heap():
    return tracemalloc.get_traced_memory()


def format_time(seconds):
    minutes, rest = divmod(round(seconds), MINUTE)
    return f'{minutes:02}:{rest:02}'


class MemoryFormatter(ProgressBarFormatter):
    def __init__(
        self, stream, color=BLUE, colors=False, usage=(read_rss, read_heap), *, heap=False
    ):
        super().__init__(stream, color, colors=colors)
        self.colors = colors
        self.read_rss, self.read_heap = usage
        self.heap = heap
        self.start = time.monotonic()
        if heap and not tracemalloc.is_tracing():
            tracemalloc.start()

    def _name(self, event):
        return format_size(self.read_rss())

    def _info(self):
        lines = (
            ('rss', format_size(self.read_rss()), RED),
            ('time', format_time(time.monotonic() - self.start), BRIGHT_BLUE),
        )
        if self.heap:
            used, total = self.read_heap()
            lines = (
                ('heap used', format_size(used), GREEN),
                ('heap total', format_size(total), YELLOW),
                *lines,
            )
        return ''.join(
            f'{name}: {paint(value, code, enabled=self.colors)}\n' for name, value, code in lines
        )

    def report(self, event: FileEvent):
        result = super().report(event)
        if event.index + 1 < event.count or event.count <= self.min_count:
            return result
        info = self._info()
        if self.heap:
            tracemalloc.stop()
        return f'{result or CARRIAGE_RETURN}\n{info}\n'


def create_formatter(stream, colors=False, **_):
    if os.environ.get('SPLIN_PROGRESS_BAR') == '0':
        stream = io.StringIO()
    color = os.environ.get('SPLIN_PROGRESS_BAR_COLOR', BLUE)
    heap = os.environ.get('SPLIN_FORMATTER_MEMORY_HEAP') == '1'
    return MemoryFormatter(stream, color, colors, heap=heap)
