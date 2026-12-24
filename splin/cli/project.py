from itertools import chain
from pathlib import Path

from splin import config


class Project:
    def __init__(self):
        self.base = config.find_base(Path.cwd())
        self.configs = {}
        self.modules = {}
        self.always = []
        self.extra = []

    def config_of(self, directory):
        key = str(Path(directory).resolve())
        if key not in self.configs:
            self.configs[key] = config.load(key)
        return self.configs[key]

    def _of_file(self, path):
        return self.config_of(Path(path).resolve().parent)

    def _relative(self, path):
        return config.relative_to_base(path, self.base)

    def is_ignored(self, path):
        return config.is_ignored(self._of_file(path), self._relative(path))

    def plugin_names(self, files):
        configs = [self._of_file(path) for path in files]
        return list(dict.fromkeys(chain.from_iterable(found['plugins'] for found in configs)))

    def use(self, modules, always, extra):
        self.modules, self.always, self.extra = modules, always, extra

    def lint_config(self, path):
        found = self._of_file(path)
        names = dict.fromkeys([*found['plugins'], *self.always])
        plugins = [*(self.modules[name] for name in names), *self.extra]
        return found, self._relative(path), plugins
