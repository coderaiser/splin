from tapify import test

from splin import formatter
from splin.formatter import FileEvent, UnknownFormatterError, create_formatter


@test('formatter: create_formatter finds a built-in formatter')
def _(t):
    t.ok(hasattr(create_formatter('dump'), 'report'))
    t.end()


@test('formatter: create_formatter maps a dash to an underscore')
def _(t):
    t.ok(hasattr(create_formatter('progress-bar', stream=None), 'report'))
    t.end()


@test('formatter: create_formatter raises for an unknown name')
def _(t):
    try:
        create_formatter('nope')
    except UnknownFormatterError as error:
        result = str(error)
        expected = 'nope'
        t.equal(result, expected)
    t.end()


@test('formatter: create_formatter does not hide a missing import of a formatter')
def _(t):
    saved = formatter.importlib.import_module

    def fail(name):
        raise ModuleNotFoundError(name='other')

    vars(formatter.importlib)['import_module'] = fail
    try:
        formatter.create_formatter('dump')
    except ModuleNotFoundError as error:
        result = error.name
    finally:
        vars(formatter.importlib)['import_module'] = saved
    expected = 'other'
    t.equal(result, expected)
    t.end()


@test('formatter: an event is frozen')
def _(t):
    event = FileEvent('a', '', [], 0, 1, 0, 0)
    try:
        event.__setattr__('name', 'b')
    except AttributeError as error:
        result = type(error).__name__
    expected = 'FrozenInstanceError'
    t.equal(result, expected)
    t.end()
