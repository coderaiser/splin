import dataclasses
import hashlib
import json
from pathlib import Path

from splin.runner import Place, Position

CACHE_DIR = '.splin_cache'
CACHE_FILE = 'cache.json'
CACHE_TAG = (
    'Signature: 8a477f597d28d172789f06886806bc55\n'
    '# This file is a cache directory tag created by splin.\n'
    '# For information about cache directory tags see https://bford.info/cachedir/\n'
)


def _stamp(path):
    try:
        stat = path.stat()
    except OSError:
        return None
    return [stat.st_mtime_ns, stat.st_size]


def options_key(*parts):
    return hashlib.sha256(json.dumps(parts, sort_keys=True, default=str).encode()).hexdigest()


class FileCache:
    def __init__(self, directory, key, *, enabled, fresh):
        self.directory = Path(directory) / CACHE_DIR
        self.path = self.directory / CACHE_FILE
        self.key = key
        self.enabled = enabled
        self.entries = {}
        if enabled and not fresh and self.path.exists():
            self.entries = json.loads(self.path.read_text())

    def get(self, path, *, clean_only=False):
        entry = self.entries.get(str(path))
        if not self.enabled or entry is None or (clean_only and entry['places']):
            return None
        if entry['key'] != self.key or entry['stamp'] != _stamp(path):
            return None
        return [Place(p['rule'], p['message'], Position(**p['position'])) for p in entry['places']]

    def set(self, path, places):
        stamp = _stamp(path)
        if self.enabled and stamp is not None:
            self.entries[str(path)] = {
                'key': self.key,
                'stamp': stamp,
                'places': [dataclasses.asdict(place) for place in places],
            }

    def save(self):
        if self.enabled:
            self.directory.mkdir(exist_ok=True)
            (self.directory / '.gitignore').write_text('*\n')
            (self.directory / 'CACHEDIR.TAG').write_text(CACHE_TAG)
            self.path.write_text(json.dumps(self.entries))
