from splin import splin
from splin.cli.runner.reader import read
from splin.formatter import FileEvent
from splin.runner import timed


def _lint(path, context):
    source, places = read(path)
    if source is None:
        return None, places
    plugins, rules = context.select(path)
    times = None if context.times is None else {}
    with timed(times):
        code, places = splin(
            source, fix=context.fix, plugins=plugins, rules=rules, fix_count=context.fix_count
        )
    for name, seconds in (times or {}).items():
        context.times[name] = context.times.get(name, 0) + seconds
        if context.log:
            context.log(f'splin:runner:{name} {path} {seconds * 1000:.3f}ms')
    if code != source:
        path.write_text(code)
        context.changed.append(path)
    context.cache.set(path, places)
    return source, places


def write(path, index, count, context):
    cached = context.cache.get(path, clean_only=context.fix)
    source, places = (None, cached) if cached is not None else _lint(path, context)
    context.errors_count += len(places)
    context.rules.update(dict.fromkeys(place.rule for place in places))
    context.files_count += bool(places)
    event = FileEvent(
        name=str(path),
        source=source or '',
        places=places,
        index=index,
        count=count,
        files_count=context.files_count,
        errors_count=context.errors_count,
    )
    text = context.formatter.report(event)
    if text:
        context.out.write(text)
