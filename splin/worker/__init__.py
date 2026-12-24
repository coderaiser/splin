import multiprocessing
import signal
import sys

from splin import exit_codes
from splin.cli import InvalidOptionError, main, parse_args
from splin.formatter import create_formatter

LOCAL_FORMATTERS = ('memory',)
INTERRUPT_SECONDS = 5
POLL_SECONDS = 0.05


class _Stream:
    def __init__(self, connection, kind, is_tty):
        self.connection = connection
        self.kind = kind
        self.is_tty = is_tty

    def isatty(self):
        return self.is_tty

    def write(self, text):
        self.connection.send((self.kind, text))

    def flush(self):
        return None


class _Forwarder:
    def __init__(self, connection):
        self.connection = connection

    def report(self, event):
        self.connection.send(('report', event))

    def stop(self):
        self.connection.send(('stop', None))


def _child(argv, connection, ttys):
    def forward(name, *, colors, **_):
        formatter = create_formatter(name, stream=sys.stderr, colors=colors)
        if name in LOCAL_FORMATTERS:
            return formatter
        connection.send(('formatter', (name, colors)))
        return _Forwarder(connection)

    out_tty, err_tty = ttys
    out = _Stream(connection, 'out', out_tty)
    err = _Stream(connection, 'err', err_tty)
    sys.exit(main(argv, out=out, err=err, create=forward))


class _Painter:
    def __init__(self, out, err):
        self.out = out
        self.err = err
        self.formatter = None

    def _write(self, stream, text):
        if text:
            stream.write(text)
            stream.flush()

    def paint(self, kind, data):
        match kind:
            case 'formatter':
                name, colors = data
                self.formatter = create_formatter(name, stream=self.err, colors=colors)
            case 'report':
                self._write(self.out, self.formatter.report(data))
            case 'stop':
                self.stop()
            case _:
                self._write(self.out if kind == 'out' else self.err, data)

    def stop(self):
        self._write(self.out, getattr(self.formatter, 'stop', lambda: None)())

    def tick(self):
        getattr(self.formatter, 'tick', lambda: None)()


def _draw(receiver, painter):
    while True:
        painter.tick()
        if not receiver.poll(POLL_SECONDS):
            continue
        try:
            kind, data = receiver.recv()
        except EOFError:
            return
        painter.paint(kind, data)


def _spawn(argv, out, err):
    context = multiprocessing.get_context('spawn')
    receiver, sender = context.Pipe(duplex=False)
    ttys = tuple(bool(getattr(stream, 'isatty', lambda: False)()) for stream in (out, err))
    process = context.Process(target=_child, args=(argv, sender, ttys))
    process.start()
    sender.close()
    painter = _Painter(out, err)
    try:
        _draw(receiver, painter)
        process.join()
    except KeyboardInterrupt:
        painter.stop()
        process.join(INTERRUPT_SECONDS)
        return exit_codes.WAS_STOP
    finally:
        if process.is_alive():
            process.kill()
        receiver.close()
    if process.exitcode < 0:
        painter.stop()
        err.write(f'splin: worker stopped by {signal.Signals(-process.exitcode).name}\n')
        return exit_codes.UNHANDLED
    return process.exitcode


def is_traced():
    return bool(sys.gettrace() or sys.monitoring.get_tool(sys.monitoring.COVERAGE_ID))


def _is_worker(argv):
    try:
        args = parse_args(argv)
    except InvalidOptionError:
        return False
    return not (args.no_worker or args.help or args.version or args.interactive or is_traced())


def start(argv=None, out=None, err=None):
    argv = sys.argv[1:] if argv is None else argv
    out = out or sys.stdout
    err = err or sys.stderr
    if not _is_worker(argv):
        return main(argv, out=out, err=err)
    return _spawn(argv, out, err)
