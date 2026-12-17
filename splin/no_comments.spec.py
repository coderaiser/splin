import io
import tokenize

from tapify import test

from splin._sources import ROOT, sources


def _comments(path):
    tokens = tokenize.generate_tokens(io.StringIO(path.read_text()).readline)
    return [
        f"{path.relative_to(ROOT)}:{token.start[0]}"
        for token in tokens
        if token.type == tokenize.COMMENT
    ]


@test("no_comments: no source file has a comment")
def _(t):
    expected = []
    t.deep_equal([c for path in sources(specs=False) for c in _comments(path)], expected)
    t.end()


@test("no_comments: no spec file has a comment")
def _(t):
    expected = []
    t.deep_equal([c for path in sources(specs=True) for c in _comments(path)], expected)
    t.end()
